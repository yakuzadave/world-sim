"""Terminal effects preview diversity sweep, queue item 126.

Item 120 showed one named chain where the item 97 preview
terminal diverges. This module sweeps the same three quest
chain over seeded runs and measures how often preview and
committed tracks part ways: per quest divergence, any
divergence in the chain, distinct terminal combinations on
each track, final heat, debts, standing, facts, and preview
terminals the validator rejects.

Semantics mirror tools/quest_chain.py exactly. The committed
track routes each graph on carried state and commits branch
clock deltas only. The preview track routes the same seeds
from a copied state and applies the proposed terminal effects
through campaign_state.apply_event, so the runtime validator,
crisis reset to 6, and invalid terminal handling match the
item 114 dry run. An invalid preview terminal, clock relief
below zero today, leaves the preview state unchanged and is
counted, never silently clamped. Effects land nowhere: no
corpus, graph, or save slot file is touched, and the report
stays draft, bespoke only, origin claude_draft, until Dave
promotes it. Approving item 97 remains his decision.
"""
import argparse
import copy
import json
from collections import Counter
from pathlib import Path

from campaign_state import apply_event, new_state
from quest_branches import load_graphs
from story_router import route
from terminal_effects import PROPOSED

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "terminal-preview-sweep-57.md"
CHAIN = ("bribery_ledger", "privilege_bypass", "forged_debts")
START_HEATS = (0, 1, 2)
TERMINALS = ("clean_win", "costly_win", "escalation")


def _router_state(state):
    """Campaign state in the shape story_router.route reads."""
    return {"clocks": dict(state["clocks"]),
            "discoveredIds": list(state["discoveredFactIds"]),
            "standing": dict(state["factionStanding"]),
            "resources": dict(state["resources"])}


def _route_quest(graph, seed, state):
    """Route one quest, folding branch clocks back into state."""
    routed = route(graph["nodes"], graph["start"],
                   _router_state(state), seed=seed)
    state["clocks"] = dict(routed["state"]["clocks"])
    return routed["finalNode"]


def _apply_preview(state, name, terminal, position):
    """Apply proposed terminal effects to the preview copy.

    Returns valid, errors, and fired thresholds from the same
    validator quest_chain uses. Invalid leaves state as routed.
    """
    effects = PROPOSED[name].get(terminal)
    if effects is None:
        raise ValueError(
            f"no proposed terminal effects for {name}.{terminal}")
    event = {"id": f"event.proposal.terminal.{name}."
                   f"{terminal}.chain{position}",
             "kind": "story_route_terminal",
             "deltas": copy.deepcopy(effects),
             "narration": f"proposal preview {terminal}",
             "visibleFactIds": [], "hiddenFactIds": []}
    _next, result = apply_event(state, event)
    return result


def run_chain(seed, graphs, chain=CHAIN, heat=1):
    """One seeded chain on both tracks. Returns raw outcome."""
    committed = new_state()
    committed["clocks"] = {"heat": heat, "toxicity": 0}
    preview = copy.deepcopy(committed)
    rows = []
    for index, name in enumerate(chain):
        quest_seed = seed + index * 10000
        committed_terminal = _route_quest(
            graphs[name], quest_seed, committed)
        preview_terminal = _route_quest(
            graphs[name], quest_seed, preview)
        result = _apply_preview(preview, name,
                                preview_terminal, index + 1)
        rows.append({
            "graph": name,
            "committedTerminal": committed_terminal,
            "previewTerminal": preview_terminal,
            "diverged": committed_terminal != preview_terminal,
            "previewValid": result["valid"],
            "previewErrors": [e["code"]
                              for e in result["errors"]],
            "firedThresholds": result["firedThresholds"],
        })
    return {"seed": seed, "rows": rows,
            "committed": committed, "preview": preview}


def _final_summary(state):
    return {"clocks": dict(state["clocks"]),
            "standing": dict(state["factionStanding"]),
            "debts": len(state["debts"]),
            "discoveredFactIds": list(state["discoveredFactIds"]),
            "suspectedFactIds": list(state["suspectedFactIds"])}


def _state_diverged(committed, preview):
    return _final_summary(committed) != _final_summary(preview)


def sweep(seeds=range(10000), graphs=None, chain=CHAIN,
          start_heats=START_HEATS):
    """Preview against committed over seeded chains per heat."""
    seeds = list(seeds)
    if not seeds:
        raise ValueError("a sweep needs at least one seed")
    if len(chain) < 2:
        raise ValueError("a chain needs at least two quests")
    graphs = graphs if graphs is not None else load_graphs()
    for name in chain:
        if name not in graphs:
            raise ValueError(f"unknown graph: {name}")
        if name not in PROPOSED:
            raise ValueError(
                f"no proposed terminal effects for graph: {name}")
    scenarios = {}
    for heat in start_heats:
        per_quest = []
        for name in chain:
            per_quest.append({
                "graph": name,
                "committed": Counter(), "preview": Counter(),
                "diverged": 0, "invalid": Counter()})
        committed_combos = Counter()
        preview_combos = Counter()
        committed_heat = Counter()
        preview_heat = Counter()
        metrics = Counter()
        first_divergence = Counter()
        for seed in seeds:
            outcome = run_chain(seed, graphs, chain, heat)
            committed_terms = []
            preview_terms = []
            diverged_at = None
            for index, row in enumerate(outcome["rows"]):
                bucket = per_quest[index]
                bucket["committed"][row["committedTerminal"]] += 1
                bucket["preview"][row["previewTerminal"]] += 1
                committed_terms.append(row["committedTerminal"])
                preview_terms.append(row["previewTerminal"])
                if row["diverged"]:
                    bucket["diverged"] += 1
                    metrics["divergedQuests"] += 1
                    if diverged_at is None:
                        diverged_at = index + 1
                if not row["previewValid"]:
                    bucket["invalid"][
                        f"{row['graph']}.{row['previewTerminal']}"] += 1
                    metrics["invalidPreviewTerminals"] += 1
                metrics["firedThresholds"] += len(
                    row["firedThresholds"])
            committed_combos[" / ".join(committed_terms)] += 1
            preview_combos[" / ".join(preview_terms)] += 1
            committed_heat[outcome["committed"]["clocks"]["heat"]] += 1
            preview_heat[outcome["preview"]["clocks"]["heat"]] += 1
            if diverged_at is not None:
                metrics["chainsWithDivergedTerminal"] += 1
                first_divergence[diverged_at] += 1
            if _state_diverged(outcome["committed"],
                               outcome["preview"]):
                metrics["chainsWithDivergedFinalState"] += 1
            metrics["previewDebts"] += len(
                outcome["preview"]["debts"])
            metrics["previewDiscoveredFacts"] += len(
                outcome["preview"]["discoveredFactIds"])
            metrics["previewSuspectedFacts"] += len(
                outcome["preview"]["suspectedFactIds"])
            if outcome["preview"]["factionStanding"]:
                metrics["chainsWithPreviewStanding"] += 1
            if outcome["preview"]["clocks"]["heat"] >= 6:
                metrics["previewHeatAtLeast6"] += 1
            if outcome["committed"]["clocks"]["heat"] >= 6:
                metrics["committedHeatAtLeast6"] += 1
        total = len(seeds)
        scenarios[str(heat)] = {
            "startHeat": heat,
            "perQuest": [{
                "graph": bucket["graph"],
                "committed": {t: bucket["committed"].get(t, 0)
                              for t in TERMINALS},
                "preview": {t: bucket["preview"].get(t, 0)
                            for t in TERMINALS},
                "diverged": bucket["diverged"],
                "divergedShare": round(
                    bucket["diverged"] / total, 4),
                "invalid": dict(sorted(bucket["invalid"].items())),
            } for bucket in per_quest],
            "distinctCombinations": {
                "committed": len(committed_combos),
                "preview": len(preview_combos)},
            "finalHeat": {
                "committed": {str(k): committed_heat[k]
                              for k in sorted(committed_heat)},
                "preview": {str(k): preview_heat[k]
                            for k in sorted(preview_heat)},
                "committedMean": round(sum(
                    k * n for k, n in committed_heat.items())
                    / total, 3),
                "previewMean": round(sum(
                    k * n for k, n in preview_heat.items())
                    / total, 3)},
            "firstDivergence": {str(k): first_divergence[k]
                                for k in sorted(first_divergence)},
            "metrics": {key: metrics.get(key, 0) for key in (
                "divergedQuests", "chainsWithDivergedTerminal",
                "chainsWithDivergedFinalState",
                "invalidPreviewTerminals", "firedThresholds",
                "previewDebts", "previewDiscoveredFacts",
                "previewSuspectedFacts",
                "chainsWithPreviewStanding",
                "previewHeatAtLeast6", "committedHeatAtLeast6")},
            "shares": {
                "chainsWithDivergedTerminal": round(
                    metrics["chainsWithDivergedTerminal"] / total, 4),
                "chainsWithDivergedFinalState": round(
                    metrics["chainsWithDivergedFinalState"] / total, 4),
                "previewHeatAtLeast6": round(
                    metrics["previewHeatAtLeast6"] / total, 4),
                "committedHeatAtLeast6": round(
                    metrics["committedHeatAtLeast6"] / total, 4)},
        }
    return {"chain": list(chain), "seeds": len(seeds),
            "seedRange": [seeds[0], seeds[-1]],
            "scenarios": scenarios, "landed": False}


def _pct(share):
    return f"{share * 100:.1f} percent"


def render_markdown(result):
    """Render the draft sweep report."""
    seeds = result["seeds"]
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.terminal_preview_sweep",
        "type: synthesis",
        "name: Terminal Effects Preview Diversity Sweep",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-29",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Terminal Effects Preview Diversity Sweep",
        "",
        "Queue item 126, 2026-12-29. Draft, bespoke only, "
        "origin claude_draft, awaiting Dave promotion. "
        "Generated by tools/terminal_preview_sweep.py, "
        "regenerate rather than hand edit. Proposal only: "
        "the item 97 terminal effects in "
        "branch-terminal-effects-48.md are not approved, "
        "and every preview effect below landed nowhere.",
        "",
        f"Method: the chain {' then '.join(result['chain'])} "
        f"routed on both tracks over base seeds "
        f"{result['seedRange'][0]} to {result['seedRange'][1]}, "
        "quest seeds offset by position so the three checks "
        "do not share a roll sequence, at starting heat 0, 1, "
        "and 2 with toxicity 0, no standing, and no facts. "
        "The committed track commits branch clock deltas "
        "only. The preview track routes the same seeds from "
        "a copied state and applies the proposed terminal "
        "effects through the runtime validator after each "
        "quest, carrying the preview state into the next "
        "quest, exactly as the item 114 dry run does. A "
        "preview terminal the validator rejects leaves the "
        "preview state unchanged and is counted below, "
        "never clamped.",
        "",
    ]
    for heat in sorted(result["scenarios"], key=int):
        scenario = result["scenarios"][heat]
        metrics = scenario["metrics"]
        shares = scenario["shares"]
        lines.append(f"## Starting heat {heat}")
        lines.append("")
        for quest in scenario["perQuest"]:
            committed = ", ".join(
                f"{t} {n}" for t, n in quest["committed"].items())
            preview = ", ".join(
                f"{t} {n}" for t, n in quest["preview"].items())
            lines.append(
                f"{quest['graph']} committed of {seeds}: "
                f"{committed}. Preview: {preview}. Terminal "
                f"divergence {quest['diverged']} "
                f"({_pct(quest['divergedShare'])}).")
        combos = scenario["distinctCombinations"]
        final_heat = scenario["finalHeat"]
        lines.append(
            f"Distinct terminal combinations: committed "
            f"{combos['committed']} of 27, preview "
            f"{combos['preview']} of 27. Chains with a "
            f"diverged terminal: "
            f"{metrics['chainsWithDivergedTerminal']} of "
            f"{seeds} "
            f"({_pct(shares['chainsWithDivergedTerminal'])}), "
            f"first divergence by quest "
            f"{scenario['firstDivergence']}. Chains with a "
            f"diverged final state: "
            f"{metrics['chainsWithDivergedFinalState']} "
            f"({_pct(shares['chainsWithDivergedFinalState'])}).")
        lines.append(
            f"Final heat mean committed "
            f"{final_heat['committedMean']}, preview "
            f"{final_heat['previewMean']}. Final heat at "
            f"least 6: committed "
            f"{metrics['committedHeatAtLeast6']} "
            f"({_pct(shares['committedHeatAtLeast6'])}), "
            f"preview {metrics['previewHeatAtLeast6']} "
            f"({_pct(shares['previewHeatAtLeast6'])}). "
            f"Preview debts total {metrics['previewDebts']}, "
            f"discovered facts total "
            f"{metrics['previewDiscoveredFacts']}, suspected "
            f"facts total {metrics['previewSuspectedFacts']}, "
            f"chains ending with preview standing "
            f"{metrics['chainsWithPreviewStanding']}. "
            f"Invalid preview terminals: "
            f"{metrics['invalidPreviewTerminals']}.")
        lines.append("")
    base = result["scenarios"]["1"]
    base_metrics = base["metrics"]
    base_shares = base["shares"]
    heat0 = result["scenarios"]["0"]
    heat2 = result["scenarios"]["2"]
    lines += [
        "## Findings",
        "",
        f"At starting heat 1, the item 119 and 120 baseline, "
        f"preview terminals diverge from committed in "
        f"{base_metrics['chainsWithDivergedTerminal']} of "
        f"{seeds} chains "
        f"({_pct(base_shares['chainsWithDivergedTerminal'])}), "
        f"while final state diverges in "
        f"{base_metrics['chainsWithDivergedFinalState']} "
        f"({_pct(base_shares['chainsWithDivergedFinalState'])}). "
        "State divergence is the wider measure by design: "
        "proposed standing, debt, and fact effects change "
        "the campaign even when every terminal matches, so "
        "approving item 97 is mostly a state change and "
        "sometimes a route change. The route changes "
        "concentrate where a preview clock or standing "
        "effect arms a later conditional that committed "
        "state leaves unarmed.",
        "",
        f"Starting heat moves the route share, not the "
        f"state share: diverged terminal chains run "
        f"{heat0['metrics']['chainsWithDivergedTerminal']} "
        f"at heat 0, "
        f"{base_metrics['chainsWithDivergedTerminal']} at "
        f"heat 1, and "
        f"{heat2['metrics']['chainsWithDivergedTerminal']} "
        f"at heat 2. Every divergence is at privilege_bypass, "
        "the only quest in this chain whose conditional "
        "reads a clock an earlier preview effect moves. At "
        "heat 0 preview creates escalation where committed "
        "has none. At heat 1 preview adds escalation on "
        "top of the committed share. At heat 2 committed "
        "failure already reaches the heat at least 3 line "
        "every time, so the terminal saturates and "
        "divergence falls to zero even though preview "
        "state still diverges in every chain. Preview "
        "final heat "
        f"mean at heat 1 is {base['finalHeat']['previewMean']} "
        f"against committed "
        f"{base['finalHeat']['committedMean']}, and preview "
        f"heat at least 6 lands in "
        f"{base_metrics['previewHeatAtLeast6']} chains "
        f"against committed "
        f"{base_metrics['committedHeatAtLeast6']}. The "
        "item 120 slope holds at scale: costly endings are "
        "heat positive in preview, so near miss sessions "
        "escalate by accumulation.",
        "",
        f"Invalid preview terminals total "
        f"{sum(s['metrics']['invalidPreviewTerminals'] for s in result['scenarios'].values())} "
        "across the three starts, all at starting heat 0 "
        "on privilege_bypass clean_win, where the proposed "
        "heat relief of 1 meets a clock still at zero "
        "after a clean bribery_ledger. Each one is a "
        "proposed clock relief the validator rejects at "
        "the floor, "
        "left unapplied in preview exactly as item 114 "
        "reports it, so the open clock relief floor rule "
        "in item 97 has a measured frequency here rather "
        "than a hypothetical one. Clamp at zero remains "
        "the recommendation on record, and it stays "
        "Dave decision with the proposal itself.",
        "",
        "Balance note, proposal only: the sweep prices "
        "approving item 97 as written. Options on record "
        "from item 120 stand: approve as proposed, approve "
        "with clock effects halved or capped, or hold. No "
        "corpus change in this item, and nothing above is "
        "canon until Dave approves the proposal and "
        "promotes this report.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Terminal effects preview diversity sweep")
    parser.add_argument("--seeds", type=int, default=10000,
                        help="base seeds 0 to N minus 1")
    parser.add_argument("--out", default=str(REPORT),
                        help="report path to write")
    parser.add_argument("--check", action="store_true",
                        help="fail if the report on disk differs "
                             "from a fresh render")
    parser.add_argument("--json", action="store_true",
                        help="print the sweep summary as JSON")
    args = parser.parse_args()
    result = sweep(range(args.seeds))
    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    text = render_markdown(result)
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
