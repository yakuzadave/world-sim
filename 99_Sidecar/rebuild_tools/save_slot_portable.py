"""Save slot export import round trip audit, queue items 142 and 148.

A save slot used to live only as a file under saves. Moving a
campaign to another machine, or handing a slot to a fresh vault,
meant copying that file by hand with no check that what landed is
what left. This module wraps one slot in a portable bundle with a
kind and schema version stamp, validates the bundle on import
before anything is written, and audits the round trip field by
field so chain state, clocks, standing, debts, and the event log
are proven intact rather than assumed.

The bundle is private save data. It carries suspected fact IDs
exactly as the slot file does, so it never goes to the build queue
space or any other summary surface. Audit results and the report
carry suspected facts as a count only, matching the scene packet
rule. Import refuses to overwrite an existing slot unless the
caller says so, and a malformed chain position is rejected by the
same position validator the resume path uses, so an imported slot
cannot strand a chain halfway.

Queue item 148 audits the command line over the same functions.
Export and import are subcommands, with the item 142 flags kept
working. Export refuses to overwrite an existing bundle file
unless told to, conflicting or orphaned flags are usage errors
instead of being silently ignored, filesystem failures surface as
one JSON error line rather than a traceback, and validation
errors name the failing field without echoing bundle values, so
suspected fact IDs never reach stdout.
"""
import argparse
import copy
import json
import tempfile
from pathlib import Path

import save_slots
from models import CampaignState
from quest_state import validate_position
from save_slot_ui import chain_summary

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "save-slot-round-trip-audit-63.md"
BUNDLE_KIND = "vantarum.save_slot"
SCHEMA_VERSION = 1


def canonical(state):
    """Slot state as a plain dict, model defaults filled in."""
    if hasattr(state, "model_dump"):
        return state.model_dump(mode="json")
    return CampaignState(**copy.deepcopy(state)).model_dump(mode="json")


def export_bundle(name, root=None):
    """One slot as a portable bundle dict, ready to write as JSON."""
    state = save_slots.load_slot(name, root=root)
    return {"kind": BUNDLE_KIND, "schemaVersion": SCHEMA_VERSION,
            "slot": name, "state": canonical(state)}


def write_export(name, path, root=None, overwrite=False):
    """Export one slot to a bundle file. Returns the bundle.

    An existing target file is refused unless overwrite, matching
    the import side, so a bundle already on disk is never
    silently replaced.
    """
    target = Path(path)
    if target.exists() and not overwrite:
        raise FileExistsError(f"bundle file already exists: {path}")
    bundle = export_bundle(name, root=root)
    target.write_text(json.dumps(bundle, indent=2) + "\n")
    return bundle


def validate_bundle(bundle):
    """Slot name and validated state from a bundle, or raise.

    Nothing is written here. Kind, schema version, slot name, the
    campaign state model, and the active quest position all have
    to pass before import touches disk.
    """
    if not isinstance(bundle, dict):
        raise ValueError("save slot bundle must be an object")
    if bundle.get("kind") != BUNDLE_KIND:
        raise ValueError(f"bundle kind must be {BUNDLE_KIND}")
    if bundle.get("schemaVersion") != SCHEMA_VERSION:
        raise ValueError(
            f"bundle schemaVersion must be {SCHEMA_VERSION}, "
            f"got {bundle.get('schemaVersion')!r}")
    name = bundle.get("slot")
    if not save_slots.valid_slot_name(name):
        raise ValueError(f"invalid slot name: {name!r}")
    state = bundle.get("state")
    if not isinstance(state, dict):
        raise ValueError("bundle state must be an object")
    try:
        model = CampaignState(**copy.deepcopy(state))
    except ValueError as error:
        # Pydantic errors echo the offending input value. Surface
        # field paths and messages only, never bundle values, so
        # suspected fact IDs stay out of logs and stdout.
        details = getattr(error, "errors", None)
        if callable(details):
            parts = [".".join(str(part) for part in item["loc"])
                     + ": " + item["msg"] for item in details()]
            raise ValueError(
                "bundle state invalid: " + "; ".join(parts)) from None
        raise ValueError("bundle state invalid") from None
    errors = validate_position(canonical(model).get("activeQuest"))
    if errors:
        raise ValueError("; ".join(errors))
    return name, model


def import_bundle(bundle, name=None, root=None, overwrite=False):
    """Write a validated bundle into a slot root.

    The bundle slot name is used unless name overrides it, so a
    slot can land under a new name in a root that already holds
    the original. An existing target raises unless overwrite.
    """
    bundle_name, model = validate_bundle(bundle)
    target = name if name is not None else bundle_name
    path = save_slots.slot_path(target, root=root)
    if path.exists() and not overwrite:
        raise FileExistsError(f"save slot already exists: {target}")
    save_slots.save_slot(target, model, root=root)
    return target


def import_file(path, name=None, root=None, overwrite=False):
    """Import a bundle file written by write_export."""
    try:
        bundle = json.loads(Path(path).read_text())
    except json.JSONDecodeError as error:
        raise ValueError(
            f"bundle file is not valid JSON: {error.msg} "
            f"at line {error.lineno} column {error.colno}") from None
    return import_bundle(bundle, name=name, root=root,
                         overwrite=overwrite)


def diff_paths(before, after, prefix="state"):
    """Field paths where two canonical states differ, sorted."""
    if isinstance(before, dict) and isinstance(after, dict):
        paths = []
        for key in sorted(set(before) | set(after)):
            if key not in before or key not in after:
                paths.append(f"{prefix}.{key}")
            else:
                paths.extend(diff_paths(before[key], after[key],
                                        f"{prefix}.{key}"))
        return paths
    if isinstance(before, list) and isinstance(after, list):
        if len(before) != len(after):
            return [prefix]
        paths = []
        for index, (left, right) in enumerate(zip(before, after)):
            paths.extend(diff_paths(left, right,
                                    f"{prefix}[{index}]"))
        return paths
    return [] if before == after else [prefix]


def _case_summary(name, state):
    data = canonical(state)
    chain = chain_summary(data.get("activeQuest"))
    return {"slot": name, "clocks": data["clocks"],
            "discoveredCount": len(data["discoveredIds"]),
            "suspectedCount": len(data["suspectedIds"]),
            "standingCount": len(data["standing"]),
            "debtCount": len(data["debts"]),
            "resourceCount": len(data["resources"]),
            "cooldownCount": len(data["triggerCooldowns"]),
            "eventCount": len(data["eventLog"]),
            "chainIndex": chain["chainIndex"],
            "chainLength": chain["chainLength"],
            "chainRemaining": chain["chainRemaining"]}


def round_trip(name, root=None, target_root=None, target_name=None):
    """Export one slot, import it into a fresh root, compare.

    With no target root the import lands in a temporary directory
    that is removed after the comparison, so auditing a live slot
    never writes beside it. The result carries counts and chain
    fields only, never suspected fact IDs.
    """
    bundle = export_bundle(name, root=root)
    before = canonical(bundle["state"])
    if target_root is None:
        with tempfile.TemporaryDirectory() as tmp:
            return _round_trip_into(bundle, before, tmp, target_name)
    return _round_trip_into(bundle, before, target_root, target_name)


def _round_trip_into(bundle, before, target_root, target_name):
    landed = import_bundle(bundle, name=target_name, root=target_root)
    after = canonical(save_slots.load_slot(landed, root=target_root))
    diffs = diff_paths(before, after)
    summary = _case_summary(landed, after)
    summary.update({"sourceSlot": bundle["slot"], "equal": not diffs,
                    "diffs": diffs,
                    "chainBefore": chain_summary(
                        before.get("activeQuest")),
                    "chainAfter": chain_summary(
                        after.get("activeQuest"))})
    return summary


def _synthetic_cases(tmp):
    """Slots built in a temp root to stress the round trip.

    A chain advanced into its second quest, a single quest with no
    chain, a legacy slot file with no activeQuest field at all,
    and a rich slot shape state with a full event log entry and a
    chain standing on its last step.
    """
    from campaign_state import new_state
    from quest_branches import load_graphs
    from quest_chain_state import (advance_chain, save_chain_slot,
                                   start_chain)
    from quest_state import save_quest_slot, start_quest

    graphs = load_graphs()
    by_id = {g["id"]: g for g in graphs.values()}
    cases = []

    state = new_state()
    state["clocks"] = {"heat": 1, "toxicity": 2}
    state["discoveredFactIds"] = ["fact.chain_choir_house"]
    state["suspectedFactIds"] = ["fact.secret_round_trip_probe"]
    state["factionStanding"] = {"faction.municipal_enclosure": 1}
    state["debts"] = [{"creditor": "faction.municipal_enclosure",
                       "amount": 2, "reason": "toll arrears"}]
    state["resources"] = {"stamina": 5, "focus": 4}
    state["cooldowns"] = {"trigger.quota_failure": 2}
    state = start_chain(state, [
        {"graph": graphs["bribery_ledger"], "seed": 1},
        {"graph": graphs["privilege_bypass"], "seed": 1},
        {"graph": graphs["managed_water"], "seed": 7}])
    for _ in range(10):
        if state["activeQuest"]["chainIndex"] == 1:
            break
        state, _record = advance_chain(state, by_id)
    if state["activeQuest"]["chainIndex"] != 1:
        raise ValueError("synthetic chain never reached step two")
    save_chain_slot("chain_mid", state, root=tmp)
    cases.append(("chain_mid", "chain advanced into second quest"))

    single = new_state()
    single["clocks"] = {"heat": 3, "toxicity": 0}
    single = start_quest(single, graphs["bribery_ledger"], seed=7)
    save_quest_slot("single_quest", single, root=tmp)
    cases.append(("single_quest", "single quest, no chain plan"))

    legacy = Path(tmp) / "legacy_no_active.json"
    legacy.write_text(json.dumps(
        {"clocks": {"heat": 2, "toxicity": 0}}) + "\n")
    cases.append(("legacy_no_active",
                  "legacy slot file, no activeQuest field"))

    save_slots.save_slot("rich_last_step", {
        "clocks": {"heat": 6, "toxicity": 3},
        "discoveredIds": ["fact.chain_choir_house"],
        "suspectedIds": ["fact.secret_round_trip_probe"],
        "standing": {"faction.municipal_enclosure": -1},
        "debts": [{"creditor": "faction.municipal_enclosure",
                   "amount": 3, "reason": "gate fine"}],
        "resources": {"wounds": 2, "morale": 3},
        "triggerCooldowns": {"trigger.quota_failure": 1},
        "activeQuest": {
            "questId": "quest.managed_water",
            "graphId": "quest_branch.managed_water",
            "nodeId": graphs["managed_water"]["start"],
            "seed": 7, "step": 0, "path": [],
            "chainPlan": [
                {"questId": "quest.bribery_ledger",
                 "graphId": "quest_branch.bribery_ledger", "seed": 1},
                {"questId": "quest.privilege_bypass",
                 "graphId": "quest_branch.privilege_bypass",
                 "seed": 1},
                {"questId": "quest.managed_water",
                 "graphId": "quest_branch.managed_water", "seed": 7}],
            "chainIndex": 2},
        "eventLog": [{
            "kind": "quest_check", "actorId": "player",
            "sceneId": "event.quest.quest_bribery_ledger.check.1.0",
            "deltas": [{"kind": "clock", "clock": "heat",
                        "amount": 1, "reason": "toll dispute"}],
            "clockChanges": {"heat": 1},
            "factIds": ["fact.chain_choir_house"],
            "validatorStatus": "accepted", "repairAttempts": 1,
            "roll": {"roll": 14, "margin": 2}}]}, root=tmp)
    cases.append(("rich_last_step",
                  "full event log entry, chain on last step"))
    return cases


def audit(root=None, include_synthetic=True):
    """Round trip every slot in a root plus the synthetic cases."""
    cases = []
    errors = []
    for name in save_slots.list_slots(root=root):
        try:
            result = round_trip(name, root=root)
            result["case"] = "live slot"
            cases.append(result)
        except (ValueError, OSError) as error:
            errors.append(f"{name}: {error}")
    if include_synthetic:
        with tempfile.TemporaryDirectory() as tmp:
            for name, label in _synthetic_cases(tmp):
                try:
                    result = round_trip(name, root=tmp)
                    result["case"] = label
                    cases.append(result)
                except (ValueError, OSError) as error:
                    errors.append(f"{name}: {error}")
    for result in cases:
        if not result["equal"]:
            errors.append(
                f"{result['sourceSlot']}: diffs {result['diffs']}")
        if result["chainBefore"] != result["chainAfter"]:
            errors.append(f"{result['sourceSlot']}: chain drift")
    return {"kind": BUNDLE_KIND, "schemaVersion": SCHEMA_VERSION,
            "cases": cases, "errors": errors,
            "equalCount": sum(1 for c in cases if c["equal"]),
            "caseCount": len(cases)}


def render_report(result, date="2026-12-30"):
    """Draft audit report markdown from an audit result."""
    lines = [
        "---",
        "id: vantarum.synthesis.save_slot_round_trip_audit",
        "type: synthesis",
        "name: Save Slot Round Trip Audit",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        f"received: {date}",
        "tags:",
        "  - vantarum/synthesis",
        "---",
        "",
        "# Save Slot Round Trip Audit",
        "",
        f"Queue item 142, {date}. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/save_slot_portable.py, regenerate rather than hand "
        "edit.",
        "",
        "Method: every live slot under saves, plus synthetic slots "
        "built in a temporary root, exported to a portable bundle "
        f"with kind {BUNDLE_KIND} and schema version "
        f"{SCHEMA_VERSION}, imported into a fresh root, and "
        "compared field by field against the canonical state. "
        "Import validates kind, schema version, slot name, the "
        "campaign state model, and the active quest position "
        "before writing, and refuses to overwrite an existing "
        "slot unless told to. The bundle is private save data "
        "and carries suspected fact IDs as the slot file does. "
        "This report carries suspected facts as a count only.",
        "",
        f"Cases: {result['caseCount']}. Equal after round trip: "
        f"{result['equalCount']}. Errors: {len(result['errors'])}.",
        "",
    ]
    for case in result["cases"]:
        chain = (f"chain index {case['chainIndex']} of "
                 f"{case['chainLength']}, remaining "
                 f"{', '.join(case['chainRemaining']) or 'none'}"
                 if case["chainLength"] else "no chain")
        lines.extend([
            f"## {case['sourceSlot']}",
            "",
            f"Case: {case['case']}. Equal: {case['equal']}. "
            f"Diffs: {', '.join(case['diffs']) or 'none'}.",
            f"Clocks heat {case['clocks'].get('heat', 0)}, "
            f"toxicity {case['clocks'].get('toxicity', 0)}. "
            f"Discovered {case['discoveredCount']}, suspected "
            f"{case['suspectedCount']} as count only, standing "
            f"{case['standingCount']}, debts {case['debtCount']}, "
            f"resources {case['resourceCount']}, cooldowns "
            f"{case['cooldownCount']}, events "
            f"{case['eventCount']}. {chain}.",
            "",
        ])
    if result["errors"]:
        lines.extend(["## Errors", ""] +
                     [f"- {error}" for error in result["errors"]] +
                     [""])
    lines.extend([
        "Legacy note: a slot file written before activeQuest "
        "existed exports with activeQuest null filled in by the "
        "model, and that canonical form is what round trips "
        "equal. No live slot file is rewritten by the audit.",
        "",
    ])
    return "\n".join(lines)


def _error(message, code=1):
    print(json.dumps({"error": message}))
    return code


def _run_export(slot, path, root, overwrite):
    bundle = write_export(slot, path, root=root,
                          overwrite=overwrite)
    print(json.dumps({"exported": bundle["slot"], "path": str(path),
                      "kind": bundle["kind"],
                      "schemaVersion": bundle["schemaVersion"]},
                     indent=2))
    return 0


def _run_import(path, name, root, overwrite):
    landed = import_file(path, name=name, root=root,
                         overwrite=overwrite)
    print(json.dumps({"imported": landed}, indent=2))
    return 0


def _run_audit(root, report):
    result = audit(root=root)
    if report:
        Path(report).write_text(render_report(result))
    print(json.dumps(result, indent=2))
    return 1 if result["errors"] else 0


def main(argv=None):
    """Audit, export, or import save slot bundles.

    Subcommands: audit, export SLOT PATH, import PATH. The item
    142 flags keep working with no subcommand. Usage mistakes
    return 2 with one JSON error line, validation and filesystem
    failures return 1 the same way, and nothing here prints
    bundle state or suspected fact IDs.
    """
    args = list(argv) if argv is not None else None
    import sys
    tokens = args if args is not None else sys.argv[1:]
    try:
        if tokens and tokens[0] in ("audit", "export", "import"):
            command, rest = tokens[0], tokens[1:]
            ap = argparse.ArgumentParser(
                prog=f"save_slot_portable.py {command}")
            ap.add_argument("--root", default=None)
            ap.add_argument("--overwrite", action="store_true")
            if command == "audit":
                ap.add_argument("--report", default=None)
                parsed = ap.parse_args(rest)
                if parsed.overwrite:
                    return _error("overwrite applies to export and "
                                  "import, not audit", code=2)
                return _run_audit(parsed.root, parsed.report)
            if command == "export":
                ap.add_argument("slot")
                ap.add_argument("path")
                parsed = ap.parse_args(rest)
                return _run_export(parsed.slot, parsed.path,
                                   parsed.root, parsed.overwrite)
            ap.add_argument("path")
            ap.add_argument("--name", default=None,
                            help="slot name to import under")
            parsed = ap.parse_args(rest)
            return _run_import(parsed.path, parsed.name,
                               parsed.root, parsed.overwrite)
        ap = argparse.ArgumentParser(
            description="Save slot export import round trip audit")
        ap.add_argument("--root", default=None)
        ap.add_argument("--report", default=None,
                        help="write the draft audit report to this path")
        ap.add_argument("--slot", default=None,
                        help="export this slot instead of auditing")
        ap.add_argument("--export-to", default=None)
        ap.add_argument("--import-from", default=None)
        ap.add_argument("--name", default=None,
                        help="slot name to import under")
        ap.add_argument("--overwrite", action="store_true")
        parsed = ap.parse_args(tokens)
        if parsed.export_to and parsed.import_from:
            return _error("export and import in one run is not "
                          "supported, run them separately", code=2)
        if parsed.export_to:
            if not parsed.slot:
                return _error("slot required with export", code=2)
            if parsed.name or parsed.report:
                return _error("name and report do not apply to "
                              "export", code=2)
            return _run_export(parsed.slot, parsed.export_to,
                               parsed.root, parsed.overwrite)
        if parsed.import_from:
            if parsed.slot or parsed.report:
                return _error("slot and report do not apply to "
                              "import", code=2)
            return _run_import(parsed.import_from, parsed.name,
                               parsed.root, parsed.overwrite)
        if parsed.slot or parsed.name or parsed.overwrite:
            return _error("slot, name, and overwrite need an "
                          "export or import command", code=2)
        return _run_audit(parsed.root, parsed.report)
    except (ValueError, OSError) as error:
        return _error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
