"""Branch terminal state effects proposal, queue item 97.

Terminal nodes carry text only. The lasting consequence a quest
recipe promises therefore lands nowhere in campaign state: the
router loop terminal scene commits an event with empty deltas.
This module is the labeled proposal, not a corpus change. It holds
proposed effects for every terminal of the eleven branch graphs,
validates their shape, and dry runs each terminal through the
runtime validator and campaign state. No graph file is touched.
Dave approval is what would move effects into the graphs, teach
router_loop to fold them into the terminal scene event, and
decide the clock relief floor question named in the proposal.

Effect shape reuses the runtime delta kinds so no new event
vocabulary is invented: clock, standing, debt, fact. Every effect
carries a reason drawn from the terminal text. Bounds keep one
terminal from rewriting a campaign: at most three effects, clock
and standing amounts within two either way and never zero, debt
amounts one to three, no duplicate kind and target pair on one
terminal. Faction, creditor, and fact IDs must resolve against
the corpus, so a proposal cannot invent a creditor.
"""
import argparse
import copy
import json
import re

from campaign_state import apply_event, new_state
from corpus_loader import CORPUS, load_objects
from quest_branches import load_graphs
from runtime_validator import CLOCKS

EFFECT_KINDS = {"clock", "standing", "debt", "fact"}
MAX_EFFECTS = 3
MAX_DELTA = 2
MAX_DEBT = 3
FACT_TO = {"suspected", "discovered"}
BASELINE = {"heat": 2, "toxicity": 2}


def _clock(name, amount, reason):
    return {"kind": "clock", "clock": name, "amount": amount,
            "reason": reason}


def _standing(faction, amount, reason):
    return {"kind": "standing", "factionId": faction,
            "amount": amount, "reason": reason}


def _debt(creditor, amount, reason):
    return {"kind": "debt", "creditorId": creditor,
            "amount": amount, "reason": reason}


def _fact(fact, to, reason):
    return {"kind": "fact", "factId": fact, "to": to,
            "reason": reason}


PROPOSED = {
    "bribery_ledger": {
        "clean_win": [
            _standing("faction.the_unsigned", 1,
                      "broker pays in erasure"),
            _debt("faction.the_unsigned", 1,
                  "the erasure has a price named later")],
        "costly_win": [
            _clock("heat", 1,
                   "checkpoint clerk keeps a description and a "
                   "toll receipt with your mark"),
            _fact("fact.kel_the_unsigned", "suspected",
                  "a clerk can place your mark at the locker")],
        "escalation": [
            _clock("heat", 2,
                   "the broker names the favour in public"),
            _debt("faction.the_unsigned", 2,
                  "the broker collects early"),
            _standing("faction.the_unsigned", -1,
                      "Kel the Unsigned already knows your face")]},
    "forged_debts": {
        "clean_win": [
            _standing("faction.guild_of_stamped_mercy", 1,
                      "one forgery audited and stamped by your "
                      "choice"),
            _fact("fact.guild_of_stamped_mercy", "suspected",
                  "the queue believes the stamp, which is the "
                  "point")],
        "costly_win": [
            _standing("faction.guild_of_stamped_mercy", -1,
                      "duplicate sold to cover the audit"),
            _clock("heat", 1,
                   "a rumor carries your handwriting")],
        "escalation": [
            _debt("faction.guild_of_stamped_mercy", 2,
                  "the Guild writes that shield into your debt "
                  "column"),
            _standing("faction.guild_of_stamped_mercy", 1,
                      "Guild standing shields you from the "
                      "clerks"),
            _clock("heat", -1,
                   "the shield turns the clerks aside")]},
    "furnace_negligence": {
        "clean_win": [
            _standing("faction.free_coil_union", 1,
                      "wage claims ready to surface"),
            _fact("fact.furnace_belt", "discovered",
                  "pressure map copied during the shift song")],
        "costly_win": [
            _debt("faction.free_coil_union", 1,
                  "protection money from the union boltroom"),
            _clock("toxicity", 1,
                   "map copied in part at the open bleed")],
        "escalation": [
            _clock("toxicity", 1,
                   "bleed exposure sends the crew to the wash "
                   "trough"),
            _standing("faction.free_coil_union", -1,
                      "the shift stops on your exposure")]},
    "managed_water": {
        "clean_win": [
            _standing("faction.gravewater_kin", 1,
                      "kin names traded with respect"),
            _fact("fact.gravewater_lock", "discovered",
                  "lock tolls now have a paper trail")],
        "costly_win": [
            _standing("faction.gravewater_kin", -1,
                      "ledger copy bought with names"),
            _debt("faction.gravewater_kin", 1,
                  "a water ration cut for the week")],
        "escalation": [
            _fact("fact.gravewater_kin", "discovered",
                  "the managed ration shows its pattern"),
            _standing("faction.gravewater_kin", 1,
                      "the copy is complete")]},
    "privilege_bypass": {
        "clean_win": [
            _clock("heat", -1,
                   "permit market shifts before the seal reader "
                   "resets"),
            _fact("fact.municipal_enclosure", "suspected",
                  "service crawl walked, buyer named")],
        "costly_win": [
            _debt("faction.municipal_enclosure", 1,
                  "quiet guards keep the soft glove token as "
                  "their fee"),
            _clock("heat", 1,
                   "the guards can name who walked the crawl")],
        "escalation": [
            _clock("heat", 2,
                   "the seal audit opens"),
            _fact("fact.municipal_enclosure", "discovered",
                  "every permit sold twice gets read aloud"),
            _standing("faction.municipal_enclosure", -1,
                      "the audit names the bypass")]},
    "succession_voices": {
        "clean_win": [
            _standing("faction.second_voices", 1,
                      "heir claim moves on evidence, not volume"),
            _fact("fact.ilyra_helix_white", "discovered",
                  "voice compared against archive seal")],
        "costly_win": [
            _standing("faction.white_tile_houses", -1,
                      "white tile witnesses dispute the seal"),
            _standing("faction.second_voices", 1,
                      "standing shifts both ways"),
            _clock("heat", 1,
                   "the dispute is witnessed and remembered")],
        "escalation": [
            _standing("faction.second_voices", 1,
                      "a second hearing is granted on the spot"),
            _fact("fact.anselm_twice_heard", "discovered",
                  "Anselm Twice-Heard is already known to the "
                  "archive"),
            _debt("faction.second_voices", 1,
                  "the second hearing carries a price")]},
    "the_unweighed_ash": {
        "clean_win": [
            _standing("faction.bone_dust_reclaimers", 1,
                      "the recount holds in front of both clerks"),
            _fact("fact.bone_dust_reclaimers", "discovered",
                  "Toma enters that name in the ash ledger")],
        "costly_win": [
            _debt("faction.bone_dust_reclaimers", 1,
                  "paid for with sieve gloves and a shift of "
                  "labor"),
            _fact("fact.bone_dust_reclaimers", "suspected",
                  "one clerk keeps the first light tally as "
                  "insurance")],
        "escalation": [
            _debt("faction.bone_dust_reclaimers", 2,
                  "Toma collects the difference in public"),
            _fact("fact.bone_dust_reclaimers", "discovered",
                  "the row was sold twice on paper"),
            _clock("heat", 1,
                   "the Combine auditors arrive to an unsettled "
                   "ledger")]},
    "the_cold_safe_receipt": {
        "clean_win": [
            _standing("faction.white_tile_houses", 1,
                      "both clerks sign the correction in front "
                      "of the queue"),
            _fact("fact.the_cold_safe", "discovered",
                  "Sella Vane takes the true hand on record")],
        "costly_win": [
            _clock("heat", 1,
                   "the stamped copy carries your hand beside "
                   "the false sum"),
            _fact("fact.the_cold_safe", "suspected",
                  "the clerks keep the copy in the drawer")],
        "escalation": [
            _clock("heat", 2,
                   "the row is read aloud drawer by drawer"),
            _standing("faction.the_unsigned", -1,
                      "the true hand is named before witnesses"),
            _debt("faction.white_tile_houses", 1,
                  "the early audit carries a price")]},
    "the_mournlight_manifest": {
        "clean_win": [
            _standing("faction.gravewater_kin", 1,
                      "false crossings struck from the Kin count "
                      "in front of the queue"),
            _fact("fact.mournlight_ferry", "discovered",
                  "the clerk signs the true count")],
        "costly_win": [
            _debt("faction.gravewater_kin", 1,
                  "the true count paid for in crossings you "
                  "pole yourself"),
            _fact("fact.mournlight_ferry", "suspected",
                  "a stamped copy carries your notch beside "
                  "the false sum")],
        "escalation": [
            _clock("heat", 2,
                   "the manifest office loses face in front of "
                   "the queue"),
            _standing("faction.municipal_enclosure", -1,
                      "the false hand is named from the kin "
                      "registry page"),
            _debt("faction.gravewater_kin", 1,
                  "the registry opening carries a price")]},
    "the_short_ration_verse": {
        "clean_win": [
            _standing("faction.chain_choir", 1,
                      "the hall sings the true count back at the "
                      "board"),
            _fact("fact.chain_choir_house", "discovered",
                  "Cantor Pask chalk marks the missing line in "
                  "front of the witnesses")],
        "costly_win": [
            _debt("faction.chain_choir", 1,
                  "your name worked into the verse, sung first "
                  "at the next short board"),
            _fact("fact.chain_choir_house", "suspected",
                  "the clerk keeps the stamp and the short "
                  "count")],
        "escalation": [
            _clock("heat", 2,
                   "the short count sung at the wage office "
                   "steps"),
            _standing("faction.helix_furnace_combine", -1,
                      "the wage clerk answers in stamps no one "
                      "accepts"),
            _debt("faction.chain_choir", 1,
                  "the verse carried past the hall doors "
                  "carries a price")]},
    "the_hand_that_prayed_twice": {
        "clean_win": [
            _standing("faction.sepulcher_of_recovered_hands", 1,
                      "bench witnesses count the second prayer "
                      "aloud and the seal stays unpressed"),
            _fact("fact.implant_reliquary_vault", "discovered",
                  "the Prior opens the reliquary row in front "
                  "of the waiting rows")],
        "costly_win": [
            _debt("faction.sepulcher_of_recovered_hands", 1,
                  "your name entered beside the disputed row, "
                  "kept on file for the next hand"),
            _fact("fact.implant_reliquary_vault", "suspected",
                  "the losing claimant leaves watching you")],
        "escalation": [
            _clock("heat", 2,
                   "the whole reliquary row recounted in "
                   "public"),
            _standing("faction.white_tile_houses", -1,
                      "the factor seals the row as disputed "
                      "property anyway"),
            _debt("faction.sepulcher_of_recovered_hands", 1,
                  "the public count carries a price")]},
    "the_wet_confession": {
        "clean_win": [
            _standing("faction.gravewater_kin", 1,
                      "the queue counts slips in against slips "
                      "out and no name is read aloud"),
            _fact("fact.sluice_shrine", "discovered",
                  "the break lands on the bucket in front of "
                  "everybody")],
        "costly_win": [
            _debt("faction.gravewater_kin", 1,
                  "your name chalked beside the bucket tally, "
                  "kept for the next short round"),
            _fact("fact.sluice_shrine", "suspected",
                  "the warden keeps the bucket under your "
                  "count")],
        "escalation": [
            _clock("heat", 2,
                   "the shortfall read aloud at the lock as a "
                   "grievance with names attached"),
            _standing("faction.gravewater_kin", -1,
                      "the warden loses the bucket in public"),
            _debt("faction.free_coil_union", 1,
                  "the public count carries a price")]},
    "the_ninth_bell_count": {
        "clean_win": [
            _standing("faction.free_coil_union", 1,
                      "the cage brake settles on the missing "
                      "bell in front of the lift crew"),
            _fact("fact.furnace_nine", "discovered",
                  "loads against shifts with nowhere left "
                  "to hide")],
        "costly_win": [
            _debt("faction.free_coil_union", 1,
                  "your name in the tally cage book beside "
                  "the short shift"),
            _fact("fact.furnace_nine", "suspected",
                  "the clerk keeps the stamp under your "
                  "count")],
        "escalation": [
            _clock("heat", 2,
                   "the short bell read aloud at the quota "
                   "board with the clerk named"),
            _standing("faction.helix_furnace_combine", -1,
                      "the cage posts bells against shifts "
                      "in public"),
            _debt("faction.free_coil_union", 1,
                  "the public count carries a price")]},
    "the_gate_book_names": {
        "clean_win": [
            _standing("faction.bone_dust_reclaimers", 1,
                      "the queue answers name by name and the "
                      "book breaks in front of the crews"),
            _fact("fact.shardwind_gate", "discovered",
                  "the spent names struck from the toll "
                  "column")],
        "costly_win": [
            _debt("faction.bone_dust_reclaimers", 1,
                  "your name entered in the gate book as "
                  "surety for crews who never crossed"),
            _fact("fact.shardwind_gate", "suspected",
                  "the clerk keeps the pen under your "
                  "vouching")],
        "escalation": [
            _clock("heat", 2,
                   "the gate book read aloud at the mask "
                   "check with the clerk named"),
            _standing("faction.municipal_enclosure", -1,
                      "one clerk loses the pen in front of "
                      "the salvage crews"),
            _debt("faction.bone_dust_reclaimers", 1,
                  "the public reading carries a price")]},
}


def corpus_ids():
    """Faction and creditor object IDs, plus every fact ID in use."""
    objects = {post["id"] for _, post in load_objects()}
    facts = set()
    for path in CORPUS.rglob("*.md"):
        if "08_Templates" in path.parts:
            continue
        facts.update(re.findall(r"fact\.[a-z0-9_]+",
                                path.read_text()))
    return objects, facts


def _target(effect):
    kind = effect.get("kind")
    if kind == "clock":
        return effect.get("clock")
    if kind == "standing":
        return effect.get("factionId")
    if kind == "debt":
        return effect.get("creditorId")
    if kind == "fact":
        return effect.get("factId")
    return None


def validate_effects(graph_name, node_id, effects, objects, facts):
    """Shape and reference errors for one terminal effect list."""
    where = f"{graph_name}.{node_id}"
    errors = []
    if not isinstance(effects, list) or not effects:
        return [f"{where}: effects must be a nonempty list"]
    if len(effects) > MAX_EFFECTS:
        errors.append(f"{where}: more than {MAX_EFFECTS} effects")
    seen = set()
    for effect in effects:
        kind = effect.get("kind")
        if kind not in EFFECT_KINDS:
            errors.append(f"{where}: unknown effect kind {kind!r}")
            continue
        pair = (kind, _target(effect))
        if pair in seen:
            errors.append(f"{where}: duplicate {kind} on "
                          f"{pair[1]}")
        seen.add(pair)
        if not str(effect.get("reason") or "").strip():
            errors.append(f"{where}: {kind} effect needs a reason")
        amount = effect.get("amount")
        if kind == "clock":
            if effect.get("clock") not in CLOCKS:
                errors.append(f"{where}: unknown clock "
                              f"{effect.get('clock')!r}")
            if not isinstance(amount, int) or amount == 0 or \
                    abs(amount) > MAX_DELTA:
                errors.append(f"{where}: clock amount out of "
                              f"bounds {amount!r}")
        elif kind == "standing":
            if effect.get("factionId") not in objects:
                errors.append(f"{where}: unknown faction "
                              f"{effect.get('factionId')!r}")
            if not isinstance(amount, int) or amount == 0 or \
                    abs(amount) > MAX_DELTA:
                errors.append(f"{where}: standing amount out of "
                              f"bounds {amount!r}")
        elif kind == "debt":
            if effect.get("creditorId") not in objects:
                errors.append(f"{where}: unknown creditor "
                              f"{effect.get('creditorId')!r}")
            if not isinstance(amount, int) or \
                    not 1 <= amount <= MAX_DEBT:
                errors.append(f"{where}: debt amount out of "
                              f"bounds {amount!r}")
        elif kind == "fact":
            if effect.get("factId") not in facts:
                errors.append(f"{where}: unknown fact "
                              f"{effect.get('factId')!r}")
            if effect.get("to") not in FACT_TO:
                errors.append(f"{where}: fact to must be "
                              f"suspected or discovered")
    return errors


def terminals(graph):
    return {node_id for node_id, node in graph["nodes"].items()
            if "check" not in node
            and "conditionalBranches" not in node}


def validate_proposal(proposed=None, graphs=None):
    """Coverage, shape, and reference errors for the proposal."""
    proposed = PROPOSED if proposed is None else proposed
    graphs = load_graphs() if graphs is None else graphs
    objects, facts = corpus_ids()
    errors = []
    for name in sorted(set(proposed) - set(graphs)):
        errors.append(f"{name}: proposal for unknown graph")
    for name, graph in sorted(graphs.items()):
        want = terminals(graph)
        got = set(proposed.get(name, {}))
        for node_id in sorted(want - got):
            errors.append(f"{name}.{node_id}: terminal has no "
                          f"proposed effects")
        for node_id in sorted(got - want):
            errors.append(f"{name}.{node_id}: effects proposed "
                          f"for a non terminal node")
        for node_id in sorted(want & got):
            errors.extend(validate_effects(
                name, node_id, proposed[name][node_id],
                objects, facts))
    return errors


def dry_run(proposed=None):
    """Apply every terminal to a baseline state, commit or error.

    Baseline clocks sit at 2 so a relief effect stays in range.
    A relief effect at clock 0 is the open floor question: the
    runtime validator rejects a below zero result today, so
    adoption needs a clamp rule or a no relief at zero rule.
    """
    proposed = PROPOSED if proposed is None else proposed
    rows = {}
    for name in sorted(proposed):
        for node_id in sorted(proposed[name]):
            state = new_state()
            state["clocks"] = dict(BASELINE)
            event = {"id": f"event.terminal.{name}.{node_id}",
                     "kind": "story_route_terminal",
                     "deltas": copy.deepcopy(
                         proposed[name][node_id]),
                     "narration": node_id,
                     "visibleFactIds": [], "hiddenFactIds": []}
            state, result = apply_event(state, event)
            rows[f"{name}.{node_id}"] = {
                "valid": result["valid"],
                "errors": result["errors"],
                "clocks": state["clocks"],
                "standing": state["factionStanding"],
                "debts": len(state["debts"]),
                "discovered": state["discoveredFactIds"],
                "suspected": state["suspectedFactIds"]}
    return rows


def describe(effect):
    kind = effect["kind"]
    if kind == "clock":
        head = f"{effect['clock']} {effect['amount']:+d}"
    elif kind == "standing":
        head = f"standing {effect['factionId']} " \
               f"{effect['amount']:+d}"
    elif kind == "debt":
        head = f"debt {effect['amount']} to " \
               f"{effect['creditorId']}"
    else:
        head = f"fact {effect['factId']} to {effect['to']}"
    return f"{head}, {effect['reason']}"


def render_markdown():
    graphs = load_graphs()
    rows = dry_run()
    errors = validate_proposal(graphs=graphs)
    total = sum(len(v) for v in PROPOSED.values())
    lines = [
        "---",
        "id: vantarum.synthesis.branch_terminal_effects",
        "type: synthesis",
        "name: Branch Terminal State Effects Proposal",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-28",
        "tags:",
        "  - vantarum/synthesis",
        "---",
        "",
        "# Branch Terminal State Effects Proposal",
        "",
        "Queue item 97, 2026-12-28. Proposal, draft, bespoke "
        "only, origin claude_draft. No corpus change: the eleven "
        "branch graphs stay exactly as promoted, and nothing "
        "here lands in campaign state until Dave approves the "
        "shape and the values. Generated by "
        "tools/terminal_effects.py, regenerate rather than hand "
        "edit.",
        "",
        "## The gap",
        "",
        "Terminal nodes carry text only. The router loop "
        "terminal scene commits an event with empty deltas, so "
        "the lasting consequence the quest recipe promises, a "
        "debt named later, standing moved, a clerk who keeps "
        "your description, lands nowhere in campaign state. "
        "The check branch clock is the only state a routed "
        "quest writes today.",
        "",
        "## Proposed shape",
        "",
        "A terminal node gains an optional effects list. Each "
        "effect is a runtime delta, the same vocabulary the "
        "validator and campaign state already commit: clock, "
        "standing, debt, fact. No new event kind. Every effect "
        "carries a reason drawn from the terminal text, the way "
        "clock deltas already require one. Bounds: at most "
        "three effects per terminal, clock and standing amounts "
        "within two either way and never zero, debt amounts one "
        "to three, no duplicate kind and target pair on one "
        "terminal. Faction, creditor, and fact IDs must resolve "
        "against the corpus. Adoption also teaches router_loop "
        "to fold terminal effects into the terminal scene event "
        "deltas, so they commit through the validator like the "
        "branch clock does, once, with thresholds firing.",
        "",
        "One open rule: clock relief. Two proposed terminals "
        "relieve heat. At heat 0 the runtime validator rejects "
        "a below zero result, so adoption needs a floor rule. "
        "Options: clamp relief at zero in the terminal event, "
        "drop relief effects when the clock sits at zero, or "
        "bar relief effects from terminals entirely. Clamp is "
        "the recommendation, it keeps the fiction and never "
        "rejects a routed quest at its last scene.",
        "",
        "## Proposed effects",
        "",
        f"{total} terminals across {len(PROPOSED)} graphs, "
        f"validation errors {len(errors)}, dry run baseline "
        f"heat {BASELINE['heat']} toxicity "
        f"{BASELINE['toxicity']}, every terminal committed "
        f"through the runtime validator: "
        f"{all(r['valid'] for r in rows.values())}.",
        "",
    ]
    for name in sorted(PROPOSED):
        lines.append(f"## {name}")
        lines.append("")
        for node_id in ("clean_win", "costly_win", "escalation"):
            text = graphs[name]["nodes"][node_id]["text"]
            lines.append(f"### {node_id}")
            lines.append("")
            lines.append(text)
            lines.append("")
            for effect in PROPOSED[name][node_id]:
                lines.append(f"- {describe(effect)}.")
            lines.append("")
    lines += [
        "## Decision for Dave",
        "",
        "Approve the shape and values, approve the shape with "
        "named value changes, or hold. Approval queues the "
        "adoption increment: effects written into the eleven "
        "graphs, router_loop folding them into the terminal "
        "scene, validator coverage in quest_branches, and the "
        "clock relief floor rule. The Unweighed Ash, Cold "
        "Safe Receipt, Mournlight Manifest, Short Ration "
        "Verse, and Hand That Prayed Twice graphs are "
        "still draft, their terminals "
        "take effects only with their own promotion. Asked "
        "once, not repeated hourly.",
        "",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(
        description="Branch terminal effects proposal")
    ap.add_argument("--write", action="store_true",
                    help="write branch-terminal-effects-48.md")
    args = ap.parse_args()
    errors = validate_proposal()
    rows = dry_run()
    report = {"graphs": len(PROPOSED),
              "terminals": sum(len(v) for v in PROPOSED.values()),
              "errors": errors,
              "dryRunValid": sum(1 for r in rows.values()
                                 if r["valid"]),
              "dryRunTotal": len(rows)}
    if args.write and not errors:
        out = (CORPUS.parent
               / "branch-terminal-effects-48.md")
        out.write_text(render_markdown())
        report["written"] = out.name
    print(json.dumps(report, indent=2))
    return 1 if errors or report["dryRunValid"] != len(rows) \
        else 0


if __name__ == "__main__":
    raise SystemExit(main())
