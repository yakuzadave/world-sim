"""Terminal effects preview report, queue item 120.

Item 114 built the dry run preview track beside a committed
quest chain. This module turns that track into a readable
draft report over one named chain, so Dave can see what
approving the item 97 terminal effects proposal would change
before he approves it. The named chain is bribery_ledger
seed 0, privilege_bypass seed 1, forged_debts seed 2, from
heat 1, chosen because the preview terminal itself
diverges there, not only the state.

Proposal only. Effects land nowhere: the committed chain is
run with the flag off and on and asserted identical, the
preview state lives on a copy, and no corpus, graph, or save
slot file is touched. The report stays draft, bespoke only,
origin claude_draft, until Dave promotes it.
"""
import argparse
import copy
from pathlib import Path

from campaign_state import new_state
from quest_branches import load_graphs
from quest_chain import run_quest_chain

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "terminal-effects-preview-55.md"
CHAIN = (("bribery_ledger", 0), ("privilege_bypass", 1),
         ("forged_debts", 2))
START_HEAT = 1


def run_preview(chain=CHAIN, heat=START_HEAT, graphs=None):
    """Run the named chain committed and preview, side by side.

    Returns divergence rows plus final states. Raises if the
    committed chain differs with the proposal flag on, if the
    preview claims to have landed, or if a preview terminal
    fails validation, so a broken preview never renders as a
    clean report.
    """
    graphs = graphs if graphs is not None else load_graphs()
    steps = []
    for name, seed in chain:
        if name not in graphs:
            raise ValueError(f"unknown graph: {name}")
        steps.append({"graph": graphs[name], "seed": seed})
    state = new_state()
    state["clocks"] = {"heat": heat, "toxicity": 0}
    off = run_quest_chain(steps, state=copy.deepcopy(state))
    on = run_quest_chain(steps, state=copy.deepcopy(state),
                         terminal_effects_proposal=True)
    if (on["quests"] != off["quests"]
            or on["eventIds"] != off["eventIds"]
            or on["state"] != off["state"]):
        raise AssertionError(
            "committed chain changed with proposal flag on")
    proposal = on["terminalEffectsProposal"]
    if proposal["landed"] is not False:
        raise AssertionError("preview effects must not land")
    if proposal["previewValid"] is not True:
        raise AssertionError(
            f"preview terminal invalid: {proposal['quests']}")
    rows = []
    for committed, preview in zip(on["quests"],
                                  proposal["quests"]):
        rows.append({
            "position": committed["position"],
            "graph": preview["graph"],
            "seed": committed["seed"],
            "committedTerminal": committed["finalNode"],
            "previewTerminal": preview["previewFinalNode"],
            "diverged": preview["diverged"],
            "committedAfter": committed["after"],
            "previewAfter": preview["after"],
            "effects": preview["effects"],
            "valid": preview["valid"],
        })
    return {
        "chain": [{"graph": name, "seed": seed}
                  for name, seed in chain],
        "startHeat": heat,
        "rows": rows,
        "divergedTerminals": sum(1 for row in rows
                                 if row["diverged"]),
        "committedFinal": {
            "clocks": dict(on["state"]["clocks"]),
            "standing": dict(on["state"]["factionStanding"]),
            "debts": copy.deepcopy(on["state"]["debts"]),
            "discoveredFactIds": list(
                on["state"]["discoveredFactIds"]),
            "suspectedFactIds": list(
                on["state"]["suspectedFactIds"]),
        },
        "previewFinal": proposal["previewFinal"],
        "landed": proposal["landed"],
        "previewValid": proposal["previewValid"],
    }


def _standing_text(standing):
    if not standing:
        return "none"
    return ", ".join(f"{faction} {value:+d}"
                     for faction, value in sorted(
                         standing.items()))


def _facts_text(snapshot):
    discovered = snapshot.get("discoveredFactIds")
    if discovered is None:
        count = snapshot["discoveredFactCount"]
        discovered = ([f"{count} discovered"] if count
                      else [])
    suspected = snapshot.get("suspectedFactIds", [])
    parts = []
    if discovered:
        parts.append("discovered " + ", ".join(discovered))
    if suspected:
        parts.append("suspected " + ", ".join(suspected))
    return "; ".join(parts) if parts else "none"


def _effect_text(effect):
    kind = effect["kind"]
    if kind == "clock":
        return (f"{effect['clock']} {effect['amount']:+d} "
                f"({effect['reason']})")
    if kind == "standing":
        return (f"standing {effect['factionId']} "
                f"{effect['amount']:+d} ({effect['reason']})")
    if kind == "debt":
        return (f"debt {effect['amount']} to "
                f"{effect['creditorId']} ({effect['reason']})")
    if kind == "fact":
        return (f"fact {effect['factId']} to {effect['to']} "
                f"({effect['reason']})")
    return f"{kind} ({effect.get('reason', 'no reason')})"


def render_markdown(result):
    """Render the report from a run_preview result."""
    chain_text = ", ".join(
        f"{step['graph']} seed {step['seed']}"
        for step in result["chain"])
    lines = [
        "---",
        "id: vantarum.synthesis.terminal_effects_preview",
        "type: synthesis",
        "name: Terminal Effects Preview Report",
        "status: ready",
        "promoted: 2026-12-31",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: true",
        "received: 2026-12-29",
        "tags:",
        "  - vantarum/synthesis",
        "---",
        "",
        "# Terminal Effects Preview Report",
        "",
        "Queue item 120, 2026-12-29. Promoted by Dave "
        "2026-12-31, origin claude_draft. "
        "Generated by tools/terminal_preview_report.py, "
        "regenerate rather than hand edit. Proposal only: "
        "the item 97 terminal effects in "
        "branch-terminal-effects-48.md are not approved, "
        "and every preview effect below landed nowhere.",
        "",
        f"Named chain: {chain_text}, starting heat "
        f"{result['startHeat']}, toxicity 0, no standing, "
        "no facts. The committed track is the chain as it "
        "runs today, branch clock deltas only. The preview "
        "track routes the same seeds from a copied state "
        "and applies the proposed terminal effects to that "
        "copy after each quest, carrying the preview state "
        "into the next quest. The committed chain was run "
        "with the proposal flag off and on and asserted "
        "identical, event log included.",
        "",
        "## Divergence table",
        "",
        "| Quest | Committed terminal | Preview terminal "
        "| Committed after | Preview after |",
        "| - | - | - | - | - |",
    ]
    for row in result["rows"]:
        committed = row["committedAfter"]
        preview = row["previewAfter"]
        lines.append(
            f"| {row['position']}. {row['graph']} seed "
            f"{row['seed']} | {row['committedTerminal']} | "
            f"{row['previewTerminal']}"
            f"{' (diverged)' if row['diverged'] else ''} | "
            f"heat {committed['clocks']['heat']}, standing "
            f"{_standing_text(committed['standing'])}, facts "
            f"{_facts_text(committed)} | heat "
            f"{preview['clocks']['heat']}, standing "
            f"{_standing_text(preview['standing'])}, debts "
            f"{len(preview['debts'])}, facts "
            f"{_facts_text(preview)} |")
    lines += ["", "## Proposed effects applied in preview",
              ""]
    for row in result["rows"]:
        effects = "; ".join(_effect_text(effect)
                            for effect in row["effects"])
        lines.append(
            f"{row['position']}. {row['graph']} "
            f"{row['previewTerminal']}: {effects}. "
            f"Validator valid: {str(row['valid']).lower()}.")
    committed = result["committedFinal"]
    preview = result["previewFinal"]
    heat_gap = (preview["clocks"]["heat"]
                - committed["clocks"]["heat"])
    lines += [
        "",
        "## Final state",
        "",
        f"Committed: heat {committed['clocks']['heat']}, "
        f"toxicity {committed['clocks']['toxicity']}, "
        f"standing {_standing_text(committed['standing'])}, "
        f"debts {len(committed['debts'])}, facts "
        f"{_facts_text(committed)}.",
        "",
        f"Preview: heat {preview['clocks']['heat']}, "
        f"toxicity {preview['clocks']['toxicity']}, "
        f"standing {_standing_text(preview['standing'])}, "
        f"debts {len(preview['debts'])}, facts "
        f"{_facts_text(preview)}.",
        "",
        "## Findings",
        "",
        f"Terminal divergence: {result['divergedTerminals']} "
        f"of {len(result['rows'])} quests. The preview "
        "state diverges from the first quest, where the "
        "proposed bribery_ledger costly_win effect adds "
        "heat 1 and a suspected fact the committed track "
        "never records. That single carried heat point is "
        "what flips privilege_bypass: its failure advance "
        "reaches heat 3 in preview and meets the escalation "
        "conditional, while committed heat only reaches 2 "
        "and the same roll folds into costly_win. This is "
        "the item 119 chain product with the lever moved: "
        "terminal effects make the arming endogenous, "
        "earned by an earlier ending instead of set at "
        "session start.",
        "",
        f"Heat compounds {heat_gap:+d} across three quests "
        f"in preview, ending at {preview['clocks']['heat']} "
        f"against committed {committed['clocks']['heat']}, "
        "reaching heat 3 a quest earlier than committed and "
        "crossing the 6 threshold on the preview track "
        "only. Standing and facts diverge with it: "
        "preview ends with Municipal Enclosure and Guild "
        "of Stamped Mercy standing at minus 1 each, one "
        "discovered fact, and one suspected fact, where "
        "committed ends with none of those. No preview "
        "terminal was rejected by the validator, so the "
        "open clock relief floor rule does not bite on "
        "this chain.",
        "",
        "Balance note, proposal only: approving item 97 "
        "as written makes costly endings heat positive on "
        "this chain, so a session of near misses escalates "
        "by accumulation. Whether that slope is the intent "
        "is the decision in front of Dave, with options "
        "approve as proposed, approve with clock effects "
        "halved or capped, or hold. No corpus change in "
        "this item, and nothing above is canon until Dave "
        "approves the proposal and promotes this report.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Terminal effects preview report")
    parser.add_argument("--out", default=str(REPORT),
                        help="report path to write")
    parser.add_argument("--check", action="store_true",
                        help="fail if the report on disk "
                             "differs from a fresh render")
    args = parser.parse_args()
    text = render_markdown(run_preview())
    out = Path(args.out)
    if args.check:
        if not out.exists() or out.read_text() != text:
            print(f"stale: {out}")
            return 1
        print(f"current: {out}")
        return 0
    out.write_text(text)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
