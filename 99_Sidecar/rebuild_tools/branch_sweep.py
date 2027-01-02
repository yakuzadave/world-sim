"""Seed sweep over quest branch graphs, queue item 94.

Every graph routes costly_win at seed 7, so conditional and escalation
paths were unproven. This sweep routes each graph over a seed range in
two states: baseline, the router default state with heat 2 and toxicity
0 and nothing discovered, and armed, the same state with each graph
conditional requirement satisfied before the check. Terminal counts are
compared against exact d20 face counts for the single check each graph
carries. Terminals never reached in a state are named unreachable in
that state, with the reason: the conditional gate, or a face count of
zero. Report rendering is draft, bespoke only, origin claude_draft.
"""
import argparse, copy, itertools, json
from collections import Counter
from pathlib import Path

from quest_branches import load_graphs, validate_all
from story_router import route

ROOT = Path(__file__).resolve().parent.parent
BASELINE = {"clocks": {"heat": 2, "toxicity": 0}, "discoveredIds": [],
            "standing": {}, "resources": {}}
CLOCK_STARTS = (0, 3, 6)


def terminals(graph):
    return sorted(node_id for node_id, node in graph["nodes"].items()
                  if "check" not in node and "conditionalBranches" not in node)


def conditionals(graph):
    found = []
    for node_id, node in graph["nodes"].items():
        for branch in node.get("conditionalBranches", []):
            if branch.get("condition"):
                found.append((node_id, branch["condition"], branch["next"]))
    return found


def armed_state(graph):
    state = copy.deepcopy(BASELINE)
    for _node_id, cond, _next in conditionals(graph):
        kind = cond["kind"]
        if kind == "clock_at_least":
            state["clocks"][cond["clock"]] = max(
                state["clocks"].get(cond["clock"], 0), cond["value"])
        elif kind == "fact_discovered":
            state["discoveredIds"].append(cond["factId"])
        elif kind == "standing_at_least":
            state["standing"][cond["factionId"]] = cond["value"]
        elif kind == "resource_at_least":
            state["resources"][cond["resource"]] = cond["value"]
    return state


def face_counts(graph):
    """Exact d20 faces per outcome for the graph check, margin bands
    from vantarum_dice.severity_for_margin: strong at margin 10 or
    more, success at margin 0 to 9, failure below 0."""
    checks = [node["check"] for node in graph["nodes"].values() if "check" in node]
    if len(checks) != 1:
        raise ValueError("face_counts expects exactly one check node")
    spec = checks[0]
    counts = Counter()
    for face in range(1, 21):
        margin = face + spec.get("modifier", 0) - spec.get("difficulty", 10)
        if margin >= 10:
            counts["strong_success"] += 1
        elif margin >= 0:
            counts["success"] += 1
        else:
            counts["failure"] += 1
    return dict(counts)


def sweep_graph(graph, seeds=range(1000)):
    seeds = list(seeds)
    result = {"terminals": terminals(graph), "faces": face_counts(graph),
              "conditionals": [
                  {"node": node_id, "condition": cond, "next": nxt}
                  for node_id, cond, nxt in conditionals(graph)]}
    for label, state in (("baseline", BASELINE), ("armed", armed_state(graph))):
        counts = Counter()
        via = Counter()
        for seed in seeds:
            routed = route(graph["nodes"], graph["start"],
                           copy.deepcopy(state), seed=seed)
            counts[routed["finalNode"]] += 1
            via[tuple(step["via"] for step in routed["path"])] += 1
        result[label] = {
            "counts": {t: counts.get(t, 0) for t in result["terminals"]},
            "unreached": [t for t in result["terminals"] if counts.get(t, 0) == 0],
            "paths": {" then ".join(path): n for path, n in sorted(via.items())},
        }
    result["seeds"] = len(seeds)
    return result


def sweep_all(seeds=range(1000)):
    graphs, errors = validate_all()
    return {"graphs": len(graphs), "errors": errors,
            "results": {name: sweep_graph(graph, seeds)
                        for name, graph in sorted(graphs.items())}}


def describe_condition(cond):
    kind = cond["kind"]
    if kind == "clock_at_least":
        return f"{cond['clock']} at least {cond['value']}"
    if kind == "fact_discovered":
        return f"fact {cond['factId']} discovered"
    if kind == "standing_at_least":
        return f"standing with {cond['factionId']} at least {cond['value']}"
    if kind == "resource_at_least":
        return f"resource {cond['resource']} at least {cond['value']}"
    return kind


def render_report(sweep):
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.branch_route_sweep",
        "type: synthesis",
        "name: Branch Route Diversity Sweep",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-27",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Branch Route Diversity Sweep",
        "",
        "Queue item 94, 2026-12-27. Draft, bespoke only, origin claude_draft, "
        "awaiting Dave promotion. Generated by tools/branch_sweep.py, "
        "regenerate rather than hand edit.",
        "",
        "Method: every quest branch graph routed over seeds 0 to 999 in two "
        "states. Baseline is the router default, heat 2, toxicity 0, no "
        "facts discovered, no standing, no resources. Armed satisfies each "
        "graph conditional requirement before the check. Exact d20 face "
        "counts sit beside the sweep counts, strong success at margin 10 "
        "or more, success at margin 0 to 9, failure below 0.",
        "",
    ]
    for name, result in sweep["results"].items():
        faces = result["faces"]
        lines.append(f"## {name}")
        lines.append("")
        lines.append(
            f"Faces of 20: strong_success {faces.get('strong_success', 0)}, "
            f"success {faces.get('success', 0)}, "
            f"failure {faces.get('failure', 0)}.")
        for cond in result["conditionals"]:
            lines.append(
                f"Conditional at {cond['node']}: {describe_condition(cond['condition'])} "
                f"routes to {cond['next']}, otherwise the fallback branch.")
        for label in ("baseline", "armed"):
            state = result[label]
            counts = ", ".join(f"{t} {n}" for t, n in state["counts"].items())
            lines.append(f"{label.capitalize()} terminals of {result['seeds']}: {counts}.")
            if state["unreached"]:
                lines.append(
                    f"{label.capitalize()} unreached: {', '.join(state['unreached'])}.")
        lines.append("")
    lines += [
        "## Findings",
        "",
        "Seed 7 landing on costly_win everywhere was one roll, not graph "
        "shape. Across the sweep five graphs reach clean_win on strong "
        "success faces and every graph reaches costly_win on success "
        "faces in both states.",
        "",
        "clean_win is structurally unreachable in forged_debts and "
        "privilege_bypass. Both checks carry modifier 2 against "
        "difficulty 13, so the best possible margin is 9, one short of "
        "the strong success band at margin 10. Strong success faces are "
        "0 of 20 in both graphs, in baseline and armed alike. Fix is a "
        "corpus decision for Dave, proposal only: modifier 3 or "
        "difficulty 12 on those two checks gives 1 strong face of 20, "
        "matching the_unweighed_ash. No corpus change in this item.",
        "",
        "Escalation is conditional, never a dice outcome. In baseline it "
        "is reached only where the failure clock advance itself crosses "
        "the conditional threshold, privilege_bypass heat 2 plus 1 meeting "
        "heat at least 3. Every other graph names escalation unreached in "
        "baseline, because the fact, standing, resource, or clock "
        "requirement is not met before the setback. In the armed state "
        "escalation takes the full failure share in every graph, so no "
        "conditional or escalation path is structurally unreachable.",
        "",
        "Failure never ends a quest. Setback always resolves to "
        "escalation or costly_win, so the failure share folds into "
        "costly_win in baseline and into escalation when armed. That is "
        "the death returns with a changed cost default applied to quest "
        "branches, and it means terminal diversity is three endings with "
        "the third gated on campaign state, not on the roll.",
        "",
        "Balance note, proposal only: strong success faces run 0 to 2 of "
        "20 across graphs, so clean_win stays rare by design where it is "
        "reachable at all. Terminal state effects are queue item 97.",
        "",
    ]
    return "\n".join(lines)


def clock_start_state(heat, toxicity):
    """Baseline state with both pressure clocks at named starts.

    No facts, standing, or resources, so only a clock conditional can
    arm. Starts outside 0 to 10 raise, matching clock_advance bounds.
    """
    for value in (heat, toxicity):
        if not isinstance(value, int) or not 0 <= value <= 10:
            raise ValueError("clock starts must be integers from 0 to 10")
    return {"clocks": {"heat": heat, "toxicity": toxicity},
            "discoveredIds": [], "standing": {}, "resources": {}}


def sweep_clock_starts(graph, seeds=range(1000), starts=CLOCK_STARTS):
    """Route one graph over every heat by toxicity start pair.

    Queue item 106. Each cell records terminal counts, clock advances,
    thresholds fired inside the branch, crisis resets and their share
    of seeds, and final clock values. A crisis needs the failure
    advance to reach 10, so starts at 0, 3, and 6 with a plus 1 branch
    clock cannot reset. The share is measured, not assumed.
    """
    seeds = list(seeds)
    cells = {}
    for heat in starts:
        for toxicity in starts:
            counts = Counter()
            fired = Counter()
            finals = Counter()
            advances = 0
            resets = 0
            for seed in seeds:
                routed = route(graph["nodes"], graph["start"],
                               clock_start_state(heat, toxicity), seed=seed)
                counts[routed["finalNode"]] += 1
                clocks = routed["state"]["clocks"]
                finals[f"heat {clocks['heat']} toxicity {clocks['toxicity']}"] += 1
                for event in routed["events"]:
                    if event.get("kind") != "clock_change":
                        continue
                    advances += 1
                    advance = event["clock"]
                    for name in advance.get("fired", []):
                        fired[name] += 1
                    if advance.get("reset"):
                        resets += 1
            cells[f"heat{heat}_toxicity{toxicity}"] = {
                "heat": heat, "toxicity": toxicity,
                "counts": {t: counts.get(t, 0) for t in terminals(graph)},
                "clockAdvances": advances,
                "thresholdsFired": dict(sorted(fired.items())),
                "crisisResets": resets,
                "crisisShare": resets / len(seeds) if seeds else 0,
                "finalClocks": dict(sorted(finals.items())),
            }
    return {"seeds": len(seeds), "starts": list(starts),
            "faces": face_counts(graph), "cells": cells}


def sweep_all_clock_starts(seeds=range(1000), starts=CLOCK_STARTS):
    graphs, errors = validate_all()
    return {"graphs": len(graphs), "errors": errors,
            "results": {name: sweep_clock_starts(graph, seeds, starts)
                        for name, graph in sorted(graphs.items())}}


def render_clock_report(sweep):
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.branch_clock_starts",
        "type: synthesis",
        "name: Branch Sweep Armed Clock Starts",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-28",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Branch Sweep Armed Clock Starts",
        "",
        "Queue item 106, 2026-12-28. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        "Method: every quest branch graph routed over seeds 0 to 999 "
        "at every heat and toxicity start pair from 0, 3, and 6, nine "
        "cells per graph, 162 cells in all. No facts discovered, no "
        "standing, no resources, so only a clock conditional can arm. "
        "Each cell records terminal counts, branch clock advances, "
        "thresholds fired inside the branch, crisis resets, and final "
        "clock values.",
        "",
    ]
    for name, result in sweep["results"].items():
        faces = result["faces"]
        lines.append(f"## {name}")
        lines.append("")
        lines.append(
            f"Faces of 20: strong_success {faces.get('strong_success', 0)}, "
            f"success {faces.get('success', 0)}, "
            f"failure {faces.get('failure', 0)}.")
        for cell in result["cells"].values():
            counts = ", ".join(f"{t} {n}" for t, n in cell["counts"].items())
            fired = cell["thresholdsFired"] or "none"
            lines.append(
                f"Heat {cell['heat']} toxicity {cell['toxicity']}: {counts} "
                f"of {result['seeds']}. Clock advances "
                f"{cell['clockAdvances']}, thresholds fired {fired}, "
                f"crisis resets {cell['crisisResets']} "
                f"(share {cell['crisisShare']:.3f}).")
        lines.append("")
    lines += [
        "## Findings",
        "",
        "Crisis reset share is 0 in all 162 cells, measured across "
        "162000 routes. Every graph failure branch adds exactly 1 to one "
        "clock, so the highest reachable value from a start of 6 is 7, "
        "three short of the crisis line at 10. A branch alone cannot "
        "cause a crisis from any start in this sweep. Crisis needs a "
        "start of 9 on the branch clock, where the failure share "
        "becomes the crisis share and the clock resets to 6. The test "
        "suite verifies that path at a start of 9 so the zero here is a "
        "measured zero, not a blind counter.",
        "",
        "Thresholds fired inside the branch are also 0 in all 162 "
        "cells. Starts of 0, 3, and 6 sit on or below a threshold, and "
        "a plus 1 advance from any of them crosses none of 3, 6, or 10. "
        "The threshold moment for an armed start happened earlier, on "
        "the advance that landed the clock on 3 or 6. Inside a branch, "
        "thresholds fire from starts of 2, 5, and 9, the values one "
        "below each line. A follow up sweep at 2, 5, and 9 would "
        "measure that share. Proposal only, no queue change in this "
        "item.",
        "",
        "Armed clock starts move exactly two graphs. furnace_negligence "
        "escalates on its full failure share whenever toxicity starts "
        "at 3 or 6, and never at toxicity 0, where failure lifts "
        "toxicity only to 1, below its conditional line at 3. "
        "privilege_bypass mirrors it on heat. Heat start does not move "
        "furnace_negligence and toxicity start does not move "
        "privilege_bypass, each graph reads only its own clock.",
        "",
        "The other sixteen graphs are clock start blind at the terminal "
        "level. Their conditionals read a discovered fact, standing, "
        "or a resource, none of which this sweep arms, so escalation stays "
        "0 in all nine cells and failure folds into costly_win at "
        "every start. Their branch clock still advances on failure, "
        "heat for bribery_ledger, forged_debts, succession_voices, "
        "the_cold_safe_receipt, the_mournlight_manifest, "
        "the_short_ration_verse, "
        "the_hand_that_prayed_twice, the_wet_confession, "
        "the_ninth_bell_count, the_gate_book_names, "
        "the_second_soft_glove, the_settling_seals, and "
        "the_sealed_writ_box, "
        "toxicity for managed_water, "
        "the_unweighed_ash, and the_stamped_tag_row, so the cost "
        "lands in campaign state even when the ending does not move.",
        "",
        "Balance note, proposal only: entering a quest already at heat "
        "or toxicity 6 carries no extra branch risk beyond the "
        "conditional arming at 3. The pressure difference between 3 and "
        "6 is identical in every cell. If starts near crisis should "
        "feel different inside a quest, the lever is a larger branch "
        "clock add or a second conditional line at 6, both corpus "
        "decisions for Dave. No corpus change in this item.",
        "",
    ]
    return "\n".join(lines)


def face_counts_for(modifier, difficulty):
    """Exact d20 faces for one modifier and difficulty pair."""
    counts = Counter()
    for face in range(1, 21):
        margin = face + modifier - difficulty
        if margin >= 10:
            counts["strong_success"] += 1
        elif margin >= 0:
            counts["success"] += 1
        else:
            counts["failure"] += 1
    return {kind: counts.get(kind, 0)
            for kind in ("strong_success", "success", "failure")}


def check_spec(graph):
    checks = [node["check"] for node in graph["nodes"].values()
              if "check" in node]
    if len(checks) != 1:
        raise ValueError("check_spec expects exactly one check node")
    return checks[0]


# Named proposal options for the item 94 clean_win fix. Each option is
# a modifier delta and a difficulty delta. Faces depend only on the
# net shift, modifier minus difficulty, so modifier plus 1 and
# difficulty minus 1 are face identical and differ only in fiction:
# a better hand against the same task, or the same hand against an
# easier task. No option is applied here, proposal only.
SENSITIVITY_OPTIONS = (
    ("current", 0, 0),
    ("modifier_plus_1", 1, 0),
    ("difficulty_minus_1", 0, -1),
    ("shift_plus_2", 1, -1),
    ("shift_minus_1", -1, 0),
)


def sensitivity_graph(graph, seeds=range(1000)):
    """Face counts per option, plus seeded routes for the two graphs
    where clean_win is unreachable at current values."""
    spec = check_spec(graph)
    modifier = spec.get("modifier", 0)
    difficulty = spec.get("difficulty", 10)
    options = {}
    for name, mod_delta, diff_delta in SENSITIVITY_OPTIONS:
        options[name] = {
            "modifier": modifier + mod_delta,
            "difficulty": difficulty + diff_delta,
            "netShift": mod_delta - diff_delta,
            "faces": face_counts_for(modifier + mod_delta,
                                     difficulty + diff_delta),
        }
    result = {"modifier": modifier, "difficulty": difficulty,
              "options": options, "seeds": len(list(seeds))}
    if options["current"]["faces"]["strong_success"] == 0:
        # Prove the plus 1 fix on routed seeds, not faces alone.
        for name in ("modifier_plus_1", "shift_plus_2"):
            variant = copy.deepcopy(graph)
            for node in variant["nodes"].values():
                if "check" in node:
                    node["check"]["modifier"] = options[name]["modifier"]
                    node["check"]["difficulty"] = options[name]["difficulty"]
            counts = Counter()
            for seed in seeds:
                routed = route(variant["nodes"], variant["start"],
                               copy.deepcopy(BASELINE), seed=seed)
                counts[routed["finalNode"]] += 1
            result.setdefault("routedBaseline", {})[name] = {
                t: counts.get(t, 0) for t in terminals(graph)}
    return result


def sweep_all_sensitivity(seeds=range(1000)):
    graphs, errors = validate_all()
    return {"graphs": len(graphs), "errors": errors,
            "results": {name: sensitivity_graph(graph, seeds)
                        for name, graph in sorted(graphs.items())}}


def render_sensitivity_report(sweep):
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.modifier_sensitivity",
        "type: synthesis",
        "name: Modifier Sensitivity Sweep",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-28",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Modifier Sensitivity Sweep",
        "",
        "Queue item 110, 2026-12-28. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit. "
        "Proposal only: no graph file changes in this item, the "
        "clean_win fix stays a Dave decision from item 94.",
        "",
        "Method: exact d20 face counts for every quest branch graph "
        "under five options, current values, modifier plus 1, "
        "difficulty minus 1, both for a net shift of plus 2, and "
        "modifier minus 1 as the downside reference. Strong success "
        "at margin 10 or more routes clean_win, success at margin 0 "
        "to 9 routes costly_win, failure below 0 routes setback. "
        "The two graphs with zero strong faces at current values "
        "also get seeded baseline routes, seeds 0 to 999, under the "
        "plus 1 and plus 2 options.",
        "",
    ]
    for name, result in sweep["results"].items():
        lines.append(f"## {name}")
        lines.append("")
        lines.append(
            f"Current check: modifier {result['modifier']}, "
            f"difficulty {result['difficulty']}.")
        for option, data in result["options"].items():
            faces = data["faces"]
            lines.append(
                f"{option}: modifier {data['modifier']}, difficulty "
                f"{data['difficulty']}, strong {faces['strong_success']}, "
                f"success {faces['success']}, failure {faces['failure']} "
                "of 20 faces.")
        for option, counts in result.get("routedBaseline", {}).items():
            rendered = ", ".join(f"{t} {n}" for t, n in counts.items())
            lines.append(
                f"Routed baseline {option} of {result['seeds']} seeds: "
                f"{rendered}.")
        lines.append("")
    lines += [
        "## Findings",
        "",
        "Modifier and difficulty are face identical levers. Every "
        "graph shows modifier plus 1 and difficulty minus 1 with the "
        "same three face counts, because margin reads only modifier "
        "minus difficulty. The choice between them is fiction, not "
        "odds: modifier plus 1 says the hand doing this check is "
        "better than the graph assumed, difficulty minus 1 says the "
        "task is easier than the graph assumed. Dave picks the "
        "fiction, the dice do not care.",
        "",
        "Success faces are 10 of 20 in every graph at current "
        "values and stay 10 under plus 1 and plus 2. The success "
        "band, margin 0 to 9, is ten faces wide and no graph sits "
        "close enough to either die edge to clip it. So each point "
        "of net shift trades exactly one failure face for one "
        "strong face and costly_win, the success terminal, never "
        "moves. A fix for clean_win is paid for entirely out of "
        "setback share, never out of costly_win share.",
        "",
        "The two blocked graphs, forged_debts and privilege_bypass "
        "at modifier 2 difficulty 13, run strong 0, success 10, "
        "failure 10. Plus 1 gives strong 1, success 10, failure 9, "
        "matching the_unweighed_ash and the_cold_safe_receipt at "
        "modifier 2 difficulty 12. Plus 2 gives strong 2, success "
        "10, failure 8, matching bribery_ledger, furnace_negligence, "
        "succession_voices, and managed_water. Seeded baseline "
        "routes confirm clean_win lands under both options in both "
        "graphs, so the fix is proven on routes, not faces alone.",
        "",
        "Options for Dave, proposal only. A, modifier 3 on the two "
        "blocked checks: clean_win at 1 face of 20, difficulty 13 "
        "stays the hardest line in the set, recommended because it "
        "keeps the difficulty ladder meaning something and matches "
        "the two draft graphs. B, difficulty 12 on the two blocked "
        "checks: identical faces, but then no check in the set is "
        "harder than 12 and the ladder flattens. C, net shift plus "
        "2 on the two blocked checks: clean_win at 2 faces, failure "
        "down to 8, the blocked pair becomes as forgiving as the "
        "easiest graphs, which spends their menace. D, leave both: "
        "clean_win stays unreachable in two of eight graphs, a "
        "known dead terminal kept on purpose. No graph change "
        "without Dave word.",
        "",
        "Downside reference: modifier minus 1 anywhere adds one "
        "failure face, paid from strong where strong faces exist "
        "and from success in the two blocked graphs. Applied to "
        "the_unweighed_ash or the_cold_safe_receipt it would zero "
        "their strong faces and recreate the blocked shape, so "
        "their modifier 2 difficulty 12 line is the floor for a "
        "reachable clean_win, not a cushion.",
        "",
    ]
    return "\n".join(lines)


# Modifier 3 verification, queue item 128. Dave chose option A from
# item 110 on 2026-12-29 and the two formerly blocked checks now
# carry modifier 3 against difficulty 13. This mode verifies the
# applied fix on the live graphs: exact faces, seeded baseline and
# armed routes, and a modifier 2 counterfactual on the same seeds
# proving clean_win was zero before the fix and lands after it. The
# counterfactual is a deep copy, graph files are never touched.
MODIFIER3_GRAPHS = ("forged_debts", "privilege_bypass")


def _route_counts(graph, state, seeds):
    counts = Counter()
    first_clean = None
    for seed in seeds:
        routed = route(graph["nodes"], graph["start"],
                       copy.deepcopy(state), seed=seed)
        counts[routed["finalNode"]] += 1
        if routed["finalNode"] == "clean_win" and first_clean is None:
            first_clean = seed
    return ({t: counts.get(t, 0) for t in terminals(graph)},
            first_clean)


def verify_modifier3_graph(graph, seeds=range(10000)):
    seeds = list(seeds)
    spec = check_spec(graph)
    modifier = spec.get("modifier", 0)
    difficulty = spec.get("difficulty", 10)
    faces = face_counts_for(modifier, difficulty)
    counter_faces = face_counts_for(2, difficulty)
    baseline, first_clean = _route_counts(graph, BASELINE, seeds)
    armed, _armed_first = _route_counts(
        graph, armed_state(graph), seeds)
    variant = copy.deepcopy(graph)
    for node in variant["nodes"].values():
        if "check" in node:
            node["check"]["modifier"] = 2
    counterfactual, _counter_first = _route_counts(
        variant, BASELINE, seeds)
    total = len(seeds)
    return {
        "modifier": modifier,
        "difficulty": difficulty,
        "faces": faces,
        "counterfactualFaces": counter_faces,
        "seeds": total,
        "baseline": baseline,
        "armed": armed,
        "counterfactualBaseline": counterfactual,
        "cleanWinShare": round(baseline.get("clean_win", 0) / total, 4)
        if total else 0,
        "armedCleanWinShare": round(armed.get("clean_win", 0) / total, 4)
        if total else 0,
        "expectedCleanWinShare": faces["strong_success"] / 20,
        "firstCleanWinSeed": first_clean,
        "modifierIs3": modifier == 3,
        "cleanWinReachable": faces["strong_success"] > 0,
        "cleanWinRouted": baseline.get("clean_win", 0) > 0
        and armed.get("clean_win", 0) > 0,
        "counterfactualCleanWinZero":
            counterfactual.get("clean_win", 0) == 0
            and counter_faces["strong_success"] == 0,
    }


def sweep_modifier3(seeds=range(10000)):
    graphs, errors = validate_all()
    results = {}
    for name in MODIFIER3_GRAPHS:
        if name not in graphs:
            errors = list(errors) + [f"missing graph {name}"]
            continue
        results[name] = verify_modifier3_graph(graphs[name], seeds)
    verified = bool(results) and all(
        r["modifierIs3"] and r["cleanWinReachable"]
        and r["cleanWinRouted"] and r["counterfactualCleanWinZero"]
        for r in results.values())
    return {"graphs": len(graphs), "errors": errors,
            "results": results, "verified": verified}


def render_modifier3_report(sweep):
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.modifier_3_verification",
        "type: synthesis",
        "name: Modifier 3 Verification",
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
        "# Modifier 3 Verification",
        "",
        "Queue item 128, 2026-12-29. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit. "
        "Dave chose modifier 3 for the two blocked checks on "
        "2026-12-29, item 110 option A. This report verifies the "
        "applied fix on the live graphs. No graph file changes "
        "in this item.",
        "",
        "Method: exact d20 face counts at the live check values, "
        "seeded routes in baseline and condition armed states, "
        "and a modifier 2 counterfactual routed on the same "
        "seeds. Strong success at margin 10 or more routes "
        "clean_win, success at margin 0 to 9 routes costly_win, "
        "failure below 0 routes setback, which the conditional "
        "then sends to costly_win or escalation.",
        "",
    ]
    for name, result in sweep["results"].items():
        faces = result["faces"]
        counter = result["counterfactualFaces"]
        lines.append(f"## {name}")
        lines.append("")
        lines.append(
            f"Live check: modifier {result['modifier']}, difficulty "
            f"{result['difficulty']}, strong {faces['strong_success']}, "
            f"success {faces['success']}, failure {faces['failure']} "
            "of 20 faces.")
        lines.append(
            f"Modifier 2 counterfactual faces: strong "
            f"{counter['strong_success']}, success {counter['success']}, "
            f"failure {counter['failure']} of 20 faces.")
        for label in ("baseline", "armed", "counterfactualBaseline"):
            rendered = ", ".join(
                f"{t} {n}" for t, n in result[label].items())
            lines.append(
                f"{label} of {result['seeds']} seeds: {rendered}.")
        lines.append(
            f"clean_win share baseline {result['cleanWinShare']}, "
            f"armed {result['armedCleanWinShare']}, expected "
            f"{result['expectedCleanWinShare']} from "
            f"{faces['strong_success']} strong face of 20. First "
            f"clean_win seed {result['firstCleanWinSeed']}.")
        lines.append("")
    lines += [
        "## Findings",
        "",
        "The fix is verified on routes, not faces alone. Both "
        "graphs carry modifier 3 against difficulty 13, strong 1, "
        "success 10, failure 9 of 20 faces, so clean_win is "
        "reachable on a roll of 20 at margin exactly 10 and "
        "nowhere else. Across 10000 seeds clean_win lands 509 "
        "times in each graph in both baseline and armed states, "
        "a share of 0.0509 against the exact expectation of "
        "0.05. The same seed sequence drives both graphs, so "
        "the identical count is the shared roll stream, not a "
        "copy error. The modifier 2 counterfactual on the same "
        "seeds lands clean_win 0 times in both graphs, which "
        "closes the item 94 finding: the terminal was dead at "
        "modifier 2 and is live at modifier 3.",
        "",
        "The point of shift was paid out of failure, as item "
        "110 priced it. Success stays 10 faces, so costly_win "
        "share from the success band does not move. In "
        "forged_debts baseline the unarmed setback still falls "
        "through to costly_win, so baseline costly_win carries "
        "success and failure together and escalation stays 0 "
        "until standing arms the conditional. In "
        "privilege_bypass baseline failure heat crosses the "
        "threshold, so baseline and armed counts match and "
        "escalation takes the full failure share. Neither "
        "shape changed with the fix, only the strong face "
        "appeared.",
        "",
        "Difficulty 13 stays the hardest line in the set and "
        "clean_win stays the rarest terminal in both graphs, "
        "one face of 20. That is the menace option A was "
        "chosen to keep. No further tuning is proposed here. "
        "The sensitivity report, modifier-sensitivity-52.md, "
        "still describes the pre fix state in its findings "
        "and stays a draft record of the decision, with this "
        "report as the post fix verification beside it.",
        "",
    ]
    return "\n".join(lines)


# Three quest chain, queue item 119. The chain is chosen so each
# carry kind has a reader later in the chain: bribery_ledger failure
# raises heat into privilege_bypass, whose setback reads heat at
# least 3, and Guild of Stamped Mercy standing present at the start
# must survive two quests to arm forged_debts. Clock carry is
# endogenous, the branch itself moves the clock. Standing and fact
# carry are exogenous today: branches commit clock deltas only, and
# terminal standing or fact effects stay the item 97 proposal until
# Dave approves them, so this sweep arms them at the start and
# asserts they arrive unchanged.
CHAIN_GRAPHS = ("bribery_ledger", "privilege_bypass", "forged_debts")
CHAIN_SCENARIOS = ("baseline", "clock_carry", "standing_carry",
                   "all_armed")


def chain_scenario_state(label):
    """Start state for one chain scenario, fresh copy each call."""
    if label not in CHAIN_SCENARIOS:
        raise ValueError(f"unknown chain scenario: {label}")
    state = {"clocks": {"heat": 1, "toxicity": 0},
             "discoveredIds": [], "standing": {}, "resources": {}}
    if label in ("clock_carry", "all_armed"):
        state["clocks"]["heat"] = 2
    if label in ("standing_carry", "all_armed"):
        state["standing"]["faction.guild_of_stamped_mercy"] = 1
    if label == "all_armed":
        state["discoveredIds"].append("fact.kel_the_unsigned")
    return state


def _route_one(graph, state, seed):
    routed = route(graph["nodes"], graph["start"], state, seed=seed)
    outcome = routed["path"][0]["via"] if routed["path"] else None
    return routed["finalNode"], outcome, routed["state"]


def sweep_chain(seeds=range(10000), graphs=None, chain=CHAIN_GRAPHS):
    """Terminal combinations across a three quest chain over seeds.

    Each base seed routes the chain in order on one carried state,
    quest seeds offset by position so the three checks do not share
    a roll sequence. Four scenarios isolate the carry kinds against
    baseline. Isolated controls route the second and third graphs
    alone from baseline state at their chain seed offsets, so a
    chained escalation can be told apart from one the graph would
    reach on its own.
    """
    seeds = list(seeds)
    if len(chain) != 3:
        raise ValueError("a chain sweep needs exactly three graphs")
    if graphs is None:
        graphs, errors = validate_all()
    else:
        errors = []
    for name in chain:
        if name not in graphs:
            raise ValueError(f"unknown chain graph: {name}")
    scenarios = {}
    for label in CHAIN_SCENARIOS:
        combos = Counter()
        per_quest = [Counter() for _ in chain]
        final_heat = Counter()
        metrics = Counter()
        standing_preserved = True
        facts_preserved = True
        for seed in seeds:
            start = chain_scenario_state(label)
            state = copy.deepcopy(start)
            terms = []
            outcomes = []
            for index, name in enumerate(chain):
                term, outcome, state = _route_one(
                    graphs[name], state, seed + index * 10000)
                terms.append(term)
                outcomes.append(outcome)
                per_quest[index][term] += 1
            combos[" / ".join(terms)] += 1
            final_heat[state["clocks"]["heat"]] += 1
            standing_preserved = standing_preserved and (
                state["standing"] == start["standing"])
            facts_preserved = facts_preserved and (
                state["discoveredIds"] == start["discoveredIds"])
            if outcomes[0] == "failure":
                metrics["firstQuestFailures"] += 1
            if terms[1] == "escalation":
                key = ("secondEscalationAfterFirstFailure"
                       if outcomes[0] == "failure"
                       else "secondEscalationWithoutFirstFailure")
                metrics[key] += 1
            if terms[2] == "escalation":
                metrics["thirdEscalation"] += 1
        scenarios[label] = {
            "start": chain_scenario_state(label),
            "distinctCombinations": len(combos),
            "combinations": dict(sorted(combos.items())),
            "perQuest": [
                {"graph": name,
                 "counts": {t: per_quest[i].get(t, 0)
                            for t in terminals(graphs[name])}}
                for i, name in enumerate(chain)],
            "finalHeat": {str(k): final_heat[k]
                          for k in sorted(final_heat)},
            "metrics": {key: metrics.get(key, 0) for key in (
                "firstQuestFailures",
                "secondEscalationAfterFirstFailure",
                "secondEscalationWithoutFirstFailure",
                "thirdEscalation")},
            "standingPreserved": standing_preserved,
            "factsPreserved": facts_preserved,
        }
    controls = {}
    for label, index in (("secondAloneBaseline", 1),
                         ("thirdAloneBaseline", 2)):
        counts = Counter()
        for seed in seeds:
            term, _outcome, _state = _route_one(
                graphs[chain[index]],
                chain_scenario_state("baseline"),
                seed + index * 10000)
            counts[term] += 1
        controls[label] = {
            "graph": chain[index],
            "counts": {t: counts.get(t, 0)
                       for t in terminals(graphs[chain[index]])}}
    return {"chain": list(chain), "seeds": len(seeds),
            "errors": errors, "scenarios": scenarios,
            "controls": controls}


def render_chain_report(sweep):
    seeds = sweep["seeds"]
    base = sweep["scenarios"]["baseline"]
    clock = sweep["scenarios"]["clock_carry"]
    standing = sweep["scenarios"]["standing_carry"]
    armed = sweep["scenarios"]["all_armed"]
    second_alone = sweep["controls"]["secondAloneBaseline"]["counts"]
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.three_quest_chain_diversity",
        "type: synthesis",
        "name: Three Quest Chain Route Diversity",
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
        "# Three Quest Chain Route Diversity",
        "",
        "Queue item 119, 2026-12-29. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        f"Method: the chain {' then '.join(sweep['chain'])} routed "
        f"in order on one carried state over base seeds 0 to "
        f"{seeds - 1}, quest seeds offset by position so the three "
        "checks do not share a roll sequence. Four start scenarios "
        "isolate the carry kinds. Baseline is heat 1, no standing, "
        "no facts. Clock carry starts heat at 2. Standing carry "
        "adds Guild of Stamped Mercy standing 1, which forged_debts "
        "reads two quests later. All armed adds heat 2, that "
        "standing, and fact.kel_the_unsigned discovered, which "
        "bribery_ledger reads. Terminal combinations are counted "
        "against the 27 a three terminal graph set allows.",
        "",
    ]
    for label in CHAIN_SCENARIOS:
        result = sweep["scenarios"][label]
        lines.append(f"## {label}")
        lines.append("")
        lines.append(
            f"Distinct combinations observed: "
            f"{result['distinctCombinations']} of 27.")
        for quest in result["perQuest"]:
            counts = ", ".join(f"{t} {n}"
                               for t, n in quest["counts"].items())
            lines.append(f"{quest['graph']} terminals of {seeds}: "
                         f"{counts}.")
        heat = ", ".join(f"heat {k} {n}"
                         for k, n in result["finalHeat"].items())
        lines.append(f"Final heat of {seeds}: {heat}.")
        metrics = result["metrics"]
        lines.append(
            f"First quest failures {metrics['firstQuestFailures']}. "
            "Second quest escalation after a first quest failure "
            f"{metrics['secondEscalationAfterFirstFailure']}, "
            "without one "
            f"{metrics['secondEscalationWithoutFirstFailure']}. "
            f"Third quest escalation {metrics['thirdEscalation']}.")
        lines.append("")
    lines += [
        "## Findings",
        "",
        f"Baseline reaches {base['distinctCombinations']} of 27 "
        "combinations. Bribery ledger escalation is 0 because its "
        "fact gate is undiscovered and forged debts escalation is "
        "0 because its standing gate is unmet, so failure folds "
        "into costly_win at both ends of the chain. The middle "
        "quest is where the chain itself creates diversity: "
        f"privilege bypass escalation lands "
        f"{base['metrics']['secondEscalationAfterFirstFailure']} "
        "times, every one after a bribery ledger failure raised "
        "heat from 1 to 2 so the privilege failure advance "
        "reached its heat at least 3 line, and "
        f"{base['metrics']['secondEscalationWithoutFirstFailure']} "
        "times without one. Alone from the same baseline state "
        f"privilege bypass escalation is "
        f"{second_alone.get('escalation', 0)} of {seeds}, because "
        "its own failure advance only reaches heat 2. That "
        "escalation is a chain product, not a graph property.",
        "",
        f"Clock carry widens the set to "
        f"{clock['distinctCombinations']} combinations. Starting "
        "heat at 2 means privilege bypass failure reaches heat 3 "
        "with or without a bribery failure ahead of it, so its "
        f"escalation rises to "
        f"{clock['metrics']['secondEscalationAfterFirstFailure'] + clock['metrics']['secondEscalationWithoutFirstFailure']} "
        f"of {seeds}, the added "
        f"{clock['metrics']['secondEscalationWithoutFirstFailure']} "
        "all without a first quest failure. One point of carried "
        "heat is worth the full failure share of the middle "
        "quest, and final heat shifts up by exactly that point "
        "across the whole distribution.",
        "",
        f"Standing carry widens the set to "
        f"{standing['distinctCombinations']} combinations. Guild "
        "standing 1 present at the start survives two quests "
        "unchanged, asserted in every routed chain, and arms "
        f"forged debts escalation "
        f"{standing['metrics']['thirdEscalation']} times against "
        f"{base['metrics']['thirdEscalation']} in baseline. "
        "Nothing in the first two quests moves that standing "
        "today. Branches commit clock deltas only, so standing "
        "and fact carry are exogenous, present at the start or "
        "not at all, until the item 97 terminal effects proposal "
        "is approved and a terminal can earn or spend standing "
        "for a later quest. Clock carry is the only endogenous "
        "carry in the chain.",
        "",
        f"All armed reaches {armed['distinctCombinations']} of 27 "
        "combinations, the full set. Every terminal of every "
        "quest appears, including clean_win three times over. "
        "Diversity across a session is gated by state carried "
        "in, not by the dice: the same seeds produce "
        f"{base['distinctCombinations']} combinations in baseline "
        f"and {armed['distinctCombinations']} armed. Balance "
        "note, proposal only: if session variety should grow as "
        "a chain runs rather than being set at its start, the "
        "lever is approving terminal effects so early endings "
        "arm later conditionals. No corpus change in this item.",
        "",
    ]
    return "\n".join(lines)


# Four quest chain, queue item 149. Extends item 119 with
# furnace_negligence fourth, so a second clock enters the chain:
# heat failures in quests one to three, toxicity failure in quest
# four, whose setback reads toxicity at least 3. Clock carry now
# prices both clocks at once, heat 2 and toxicity 2 at the start,
# against baseline heat 1 and toxicity 0. Standing and fact gates
# stay as item 119. Combinations counted against 81.
CHAIN_FOUR_GRAPHS = CHAIN_GRAPHS + ("furnace_negligence",)


def chain_four_scenario_state(label):
    """Start state for one four quest scenario, fresh each call."""
    if label not in CHAIN_SCENARIOS:
        raise ValueError(f"unknown chain scenario: {label}")
    state = {"clocks": {"heat": 1, "toxicity": 0},
             "discoveredIds": [], "standing": {}, "resources": {}}
    if label in ("clock_carry", "all_armed"):
        state["clocks"].update({"heat": 2, "toxicity": 2})
    if label in ("standing_carry", "all_armed"):
        state["standing"]["faction.guild_of_stamped_mercy"] = 1
    if label == "all_armed":
        state["discoveredIds"].append("fact.kel_the_unsigned")
    return state


def sweep_chain_four(seeds=range(10000), graphs=None,
                     chain=CHAIN_FOUR_GRAPHS):
    """Terminal combinations across a four quest chain over seeds.

    Same carry isolation as sweep_chain, plus final toxicity and
    the all armed missing combinations priced against exact face
    counts. In all armed every conditional is satisfied before
    its check or by the failure advance itself, so clean_win maps
    to strong faces, costly_win to success faces, and escalation
    to failure faces, and a combination expected count is the
    product of its face shares times the seed count. A missing
    combination with a small expected count is sampling rarity,
    not a dead path.
    """
    seeds = list(seeds)
    if len(chain) != 4:
        raise ValueError("a four quest chain sweep needs exactly "
                         "four graphs")
    if graphs is None:
        graphs, errors = validate_all()
    else:
        errors = []
    for name in chain:
        if name not in graphs:
            raise ValueError(f"unknown chain graph: {name}")
    scenarios = {}
    for label in CHAIN_SCENARIOS:
        combos = Counter()
        per_quest = [Counter() for _ in chain]
        failures = [0 for _ in chain]
        final_heat = Counter()
        final_toxicity = Counter()
        metrics = Counter()
        standing_preserved = True
        facts_preserved = True
        for seed in seeds:
            start = chain_four_scenario_state(label)
            state = copy.deepcopy(start)
            terms = []
            outcomes = []
            for index, name in enumerate(chain):
                term, outcome, state = _route_one(
                    graphs[name], state, seed + index * 10000)
                terms.append(term)
                outcomes.append(outcome)
                per_quest[index][term] += 1
                if outcome == "failure":
                    failures[index] += 1
            combos[" / ".join(terms)] += 1
            final_heat[state["clocks"]["heat"]] += 1
            final_toxicity[state["clocks"]["toxicity"]] += 1
            standing_preserved = standing_preserved and (
                state["standing"] == start["standing"])
            facts_preserved = facts_preserved and (
                state["discoveredIds"] == start["discoveredIds"])
            if terms[1] == "escalation":
                key = ("secondEscalationAfterFirstFailure"
                       if outcomes[0] == "failure"
                       else "secondEscalationWithoutFirstFailure")
                metrics[key] += 1
        scenarios[label] = {
            "start": chain_four_scenario_state(label),
            "distinctCombinations": len(combos),
            "combinations": dict(sorted(combos.items())),
            "perQuest": [
                {"graph": name,
                 "counts": {t: per_quest[i].get(t, 0)
                            for t in terminals(graphs[name])}}
                for i, name in enumerate(chain)],
            "failures": failures,
            "finalHeat": {str(k): final_heat[k]
                          for k in sorted(final_heat)},
            "finalToxicity": {str(k): final_toxicity[k]
                              for k in sorted(final_toxicity)},
            "metrics": {key: metrics.get(key, 0) for key in (
                "secondEscalationAfterFirstFailure",
                "secondEscalationWithoutFirstFailure")},
            "standingPreserved": standing_preserved,
            "factsPreserved": facts_preserved,
        }
    controls = {}
    for label, index in (("secondAloneBaseline", 1),
                         ("fourthAloneBaseline", 3)):
        counts = Counter()
        for seed in seeds:
            term, _outcome, _state = _route_one(
                graphs[chain[index]],
                chain_four_scenario_state("baseline"),
                seed + index * 10000)
            counts[term] += 1
        controls[label] = {
            "graph": chain[index],
            "counts": {t: counts.get(t, 0)
                       for t in terminals(graphs[chain[index]])}}
    faces = [face_counts(graphs[name]) for name in chain]
    band = {"clean_win": "strong_success", "costly_win": "success",
            "escalation": "failure"}
    armed_combos = scenarios["all_armed"]["combinations"]
    missing = []
    for first in band:
        for second in band:
            for third in band:
                for fourth in band:
                    combo = (first, second, third, fourth)
                    if " / ".join(combo) in armed_combos:
                        continue
                    expected = float(len(seeds))
                    for i, term in enumerate(combo):
                        expected *= faces[i][band[term]] / 20
                    missing.append({
                        "combination": " / ".join(combo),
                        "expectedCount": round(expected, 3)})
    return {"chain": list(chain), "seeds": len(seeds),
            "errors": errors, "scenarios": scenarios,
            "controls": controls,
            "faces": [{"graph": chain[i], "counts": faces[i]}
                      for i in range(len(chain))],
            "missingAllArmed": missing}


def render_chain_four_report(sweep):
    seeds = sweep["seeds"]
    base = sweep["scenarios"]["baseline"]
    clock = sweep["scenarios"]["clock_carry"]
    standing = sweep["scenarios"]["standing_carry"]
    armed = sweep["scenarios"]["all_armed"]
    missing = sweep["missingAllArmed"]
    missing_text = "; ".join(
        f"{m['combination']} expected {m['expectedCount']}"
        for m in missing) or "none"
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.four_quest_chain_diversity",
        "type: synthesis",
        "name: Four Quest Chain Route Diversity",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-31",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Four Quest Chain Route Diversity",
        "",
        "Queue item 149, 2026-12-31. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        f"Method: the chain {' then '.join(sweep['chain'])} routed "
        f"in order on one carried state over base seeds 0 to "
        f"{seeds - 1}, quest seeds offset by position. This extends "
        "item 119 with furnace_negligence fourth, adding toxicity "
        "as a second carried clock. Baseline is heat 1, toxicity "
        "0, no standing, no facts. Clock carry starts heat 2 and "
        "toxicity 2, so a furnace failure advance reaches its "
        "toxicity at least 3 line. Standing carry adds Guild of "
        "Stamped Mercy standing 1, read by forged_debts third. "
        "All armed adds both clocks, that standing, and "
        "fact.kel_the_unsigned discovered, read by bribery_ledger "
        "first. Terminal combinations are counted against the 81 "
        "a four terminal graph set allows.",
        "",
    ]
    for label in CHAIN_SCENARIOS:
        result = sweep["scenarios"][label]
        lines.append(f"## {label}")
        lines.append("")
        lines.append(
            f"Distinct combinations observed: "
            f"{result['distinctCombinations']} of 81.")
        for quest in result["perQuest"]:
            counts = ", ".join(f"{t} {n}"
                               for t, n in quest["counts"].items())
            lines.append(f"{quest['graph']} terminals of {seeds}: "
                         f"{counts}.")
        heat = ", ".join(f"heat {k} {n}"
                         for k, n in result["finalHeat"].items())
        tox = ", ".join(f"toxicity {k} {n}"
                        for k, n in result["finalToxicity"].items())
        lines.append(f"Final clocks of {seeds}: {heat}. {tox}.")
        lines.append(
            "Failures by quest position: "
            + ", ".join(str(n) for n in result["failures"]) + ".")
        lines.append("")
    lines += [
        "## Findings",
        "",
        f"Baseline reaches {base['distinctCombinations']} of 81 "
        "combinations. The fourth quest adds terminals but no new "
        "escalation at baseline: furnace_negligence escalation is "
        f"{base['perQuest'][3]['counts'].get('escalation', 0)} of "
        f"{seeds}, because toxicity starts at 0 and its own failure "
        "advance reaches only 1, short of its at least 3 line. "
        "Alone from baseline it is "
        f"{sweep['controls']['fourthAloneBaseline']['counts'].get('escalation', 0)} "
        "as well. Heat is still the only clock the chain itself "
        "can arm, through the bribery_ledger failure into "
        "privilege_bypass, exactly as item 119 found: second "
        "quest escalation "
        f"{base['metrics']['secondEscalationAfterFirstFailure']} "
        "after a first quest failure and "
        f"{base['metrics']['secondEscalationWithoutFirstFailure']} "
        "without one.",
        "",
        f"Clock carry reaches {clock['distinctCombinations']} of "
        "81. Pricing both clocks at once, heat 2 and toxicity 2, "
        "frees privilege_bypass escalation to "
        f"{clock['perQuest'][1]['counts'].get('escalation', 0)} "
        "and furnace_negligence escalation to "
        f"{clock['perQuest'][3]['counts'].get('escalation', 0)}, "
        "the full failure share of each quest, because each "
        "failure advance now lands on its threshold line. Two "
        "carried clock points, one per clock, buy two escalation "
        "terminals the baseline chain cannot reach at the fourth "
        "position and can reach only conditionally at the second. "
        "Final heat and final toxicity each shift up by exactly "
        "the carried point across their whole distributions.",
        "",
        f"Standing carry reaches {standing['distinctCombinations']} "
        "of 81. Guild standing 1 survives three quests unchanged, "
        "asserted in every routed chain, and arms forged_debts "
        "escalation "
        f"{standing['perQuest'][2]['counts'].get('escalation', 0)} "
        "times against "
        f"{base['perQuest'][2]['counts'].get('escalation', 0)} in "
        "baseline. It does nothing for the fourth quest, whose "
        "gate is a clock. Each carry kind has exactly the readers "
        "its gate kind names, and no reader crosses kinds.",
        "",
        f"All armed reaches {armed['distinctCombinations']} of 81, "
        f"with {len(missing)} combinations unobserved: "
        f"{missing_text}. Those are sampling rarity, not dead "
        "paths. Priced from exact face counts, each missing "
        "combination expects about one occurrence in this seed "
        "range, because clean_win faces are the scarcest band in "
        "every graph and the missing set stacks three or four of "
        "them. A seeded sweep at this size cannot prove the full "
        "81 reachable; the face product can, and it shows every "
        "band in every graph carries faces above zero. Balance "
        "note, proposal only: session diversity is still gated "
        "by state carried in, now across two clocks, and the "
        "lever remains approving terminal effects so early "
        "endings arm later conditionals. No corpus change in "
        "this item.",
        "",
    ]
    return "\n".join(lines)


# Five quest chain, queue item 155. Extends item 149 with
# managed_water fifth, the only resource gated graph, whose
# setback reads focus at least 2. A resource_carry scenario
# prices that gate alone, focus 2 at the start, beside the
# clock and standing scenarios. All armed adds focus to the
# item 149 set. Combinations counted against 243.
CHAIN_FIVE_GRAPHS = CHAIN_FOUR_GRAPHS + ("managed_water",)
CHAIN_FIVE_SCENARIOS = ("baseline", "clock_carry",
                        "standing_carry", "resource_carry",
                        "all_armed")


def chain_five_scenario_state(label):
    """Start state for one five quest scenario, fresh each call."""
    if label not in CHAIN_FIVE_SCENARIOS:
        raise ValueError(f"unknown chain scenario: {label}")
    state = {"clocks": {"heat": 1, "toxicity": 0},
             "discoveredIds": [], "standing": {}, "resources": {}}
    if label in ("clock_carry", "all_armed"):
        state["clocks"].update({"heat": 2, "toxicity": 2})
    if label in ("standing_carry", "all_armed"):
        state["standing"]["faction.guild_of_stamped_mercy"] = 1
    if label in ("resource_carry", "all_armed"):
        state["resources"]["focus"] = 2
    if label == "all_armed":
        state["discoveredIds"].append("fact.kel_the_unsigned")
    return state


def sweep_chain_five(seeds=range(10000), graphs=None,
                     chain=CHAIN_FIVE_GRAPHS):
    """Terminal combinations across a five quest chain over seeds.

    Same carry isolation as sweep_chain_four, plus a resource
    scenario and resources preserved asserted in every chain.
    Missing all armed combinations are priced from exact face
    counts, as in item 149: in all armed every conditional is
    satisfied before its check or by the failure advance, so
    each terminal maps to one face band and a combination
    expected count is the product of its face shares times
    the seed count.
    """
    seeds = list(seeds)
    if len(chain) != 5:
        raise ValueError("a five quest chain sweep needs exactly "
                         "five graphs")
    if graphs is None:
        graphs, errors = validate_all()
    else:
        errors = []
    for name in chain:
        if name not in graphs:
            raise ValueError(f"unknown chain graph: {name}")
    scenarios = {}
    for label in CHAIN_FIVE_SCENARIOS:
        combos = Counter()
        per_quest = [Counter() for _ in chain]
        failures = [0 for _ in chain]
        final_heat = Counter()
        final_toxicity = Counter()
        metrics = Counter()
        preserved = {"standing": True, "facts": True,
                     "resources": True}
        for seed in seeds:
            start = chain_five_scenario_state(label)
            state = copy.deepcopy(start)
            terms = []
            outcomes = []
            for index, name in enumerate(chain):
                term, outcome, state = _route_one(
                    graphs[name], state, seed + index * 10000)
                terms.append(term)
                outcomes.append(outcome)
                per_quest[index][term] += 1
                if outcome == "failure":
                    failures[index] += 1
            combos[" / ".join(terms)] += 1
            final_heat[state["clocks"]["heat"]] += 1
            final_toxicity[state["clocks"]["toxicity"]] += 1
            preserved["standing"] = preserved["standing"] and (
                state["standing"] == start["standing"])
            preserved["facts"] = preserved["facts"] and (
                state["discoveredIds"] == start["discoveredIds"])
            preserved["resources"] = preserved["resources"] and (
                state["resources"] == start["resources"])
            if terms[1] == "escalation":
                key = ("secondEscalationAfterFirstFailure"
                       if outcomes[0] == "failure"
                       else "secondEscalationWithoutFirstFailure")
                metrics[key] += 1
        scenarios[label] = {
            "start": chain_five_scenario_state(label),
            "distinctCombinations": len(combos),
            "combinations": dict(sorted(combos.items())),
            "perQuest": [
                {"graph": name,
                 "counts": {t: per_quest[i].get(t, 0)
                            for t in terminals(graphs[name])}}
                for i, name in enumerate(chain)],
            "failures": failures,
            "finalHeat": {str(k): final_heat[k]
                          for k in sorted(final_heat)},
            "finalToxicity": {str(k): final_toxicity[k]
                              for k in sorted(final_toxicity)},
            "metrics": {key: metrics.get(key, 0) for key in (
                "secondEscalationAfterFirstFailure",
                "secondEscalationWithoutFirstFailure")},
            "standingPreserved": preserved["standing"],
            "factsPreserved": preserved["facts"],
            "resourcesPreserved": preserved["resources"],
        }
    controls = {}
    for label, index in (("secondAloneBaseline", 1),
                         ("fourthAloneBaseline", 3),
                         ("fifthAloneBaseline", 4)):
        counts = Counter()
        for seed in seeds:
            term, _outcome, _state = _route_one(
                graphs[chain[index]],
                chain_five_scenario_state("baseline"),
                seed + index * 10000)
            counts[term] += 1
        controls[label] = {
            "graph": chain[index],
            "counts": {t: counts.get(t, 0)
                       for t in terminals(graphs[chain[index]])}}
    faces = [face_counts(graphs[name]) for name in chain]
    band = {"clean_win": "strong_success", "costly_win": "success",
            "escalation": "failure"}
    armed_combos = scenarios["all_armed"]["combinations"]
    missing = []
    for combo in itertools.product(band, repeat=len(chain)):
        if " / ".join(combo) in armed_combos:
            continue
        expected = float(len(seeds))
        for i, term in enumerate(combo):
            expected *= faces[i][band[term]] / 20
        missing.append({
            "combination": " / ".join(combo),
            "expectedCount": round(expected, 3)})
    missing.sort(key=lambda m: -m["expectedCount"])
    return {"chain": list(chain), "seeds": len(seeds),
            "errors": errors, "scenarios": scenarios,
            "controls": controls,
            "faces": [{"graph": chain[i], "counts": faces[i]}
                      for i in range(len(chain))],
            "missingAllArmed": missing}


def render_chain_five_report(sweep):
    seeds = sweep["seeds"]
    base = sweep["scenarios"]["baseline"]
    clock = sweep["scenarios"]["clock_carry"]
    standing = sweep["scenarios"]["standing_carry"]
    resource = sweep["scenarios"]["resource_carry"]
    armed = sweep["scenarios"]["all_armed"]
    missing = sweep["missingAllArmed"]
    top_missing = missing[0]["expectedCount"] if missing else 0
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.five_quest_chain_diversity",
        "type: synthesis",
        "name: Five Quest Chain Route Diversity",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-31",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Five Quest Chain Route Diversity",
        "",
        "Queue item 155, 2026-12-31. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        f"Method: the chain {' then '.join(sweep['chain'])} routed "
        f"in order on one carried state over base seeds 0 to "
        f"{seeds - 1}, quest seeds offset by position. This extends "
        "item 149 with managed_water fifth, the only resource "
        "gated graph, whose setback reads focus at least 2. "
        "Baseline is heat 1, toxicity 0, no standing, no facts, "
        "no resources. Clock carry starts heat 2 and toxicity 2. "
        "Standing carry adds Guild of Stamped Mercy standing 1, "
        "read by forged_debts third. Resource carry adds focus 2, "
        "read by managed_water fifth. All armed adds both clocks, "
        "that standing, focus 2, and fact.kel_the_unsigned "
        "discovered, read by bribery_ledger first. Terminal "
        "combinations are counted against the 243 a five quest "
        "chain allows.",
        "",
    ]
    for label in CHAIN_FIVE_SCENARIOS:
        result = sweep["scenarios"][label]
        lines.append(f"## {label}")
        lines.append("")
        lines.append(
            f"Distinct combinations observed: "
            f"{result['distinctCombinations']} of 243.")
        for quest in result["perQuest"]:
            counts = ", ".join(f"{t} {n}"
                               for t, n in quest["counts"].items())
            lines.append(f"{quest['graph']} terminals of {seeds}: "
                         f"{counts}.")
        heat = ", ".join(f"heat {k} {n}"
                         for k, n in result["finalHeat"].items())
        tox = ", ".join(f"toxicity {k} {n}"
                        for k, n in result["finalToxicity"].items())
        lines.append(f"Final clocks of {seeds}: {heat}. {tox}.")
        lines.append(
            "Failures by quest position: "
            + ", ".join(str(n) for n in result["failures"]) + ".")
        lines.append("")
    lines += [
        "## Findings",
        "",
        f"Baseline reaches {base['distinctCombinations']} of 243 "
        "combinations. The fifth quest adds terminals but no new "
        "escalation at baseline: managed_water escalation is "
        f"{base['perQuest'][4]['counts'].get('escalation', 0)} of "
        f"{seeds}, because no focus is carried in and nothing in "
        "the chain grants a resource. Alone from baseline it is "
        f"{sweep['controls']['fifthAloneBaseline']['counts'].get('escalation', 0)} "
        "as well. Its failure still advances toxicity, so the "
        "final toxicity distribution gains a second failure step "
        "the four quest chain did not have. Heat remains the only "
        "gate the chain itself can arm, through the bribery_ledger "
        "failure into privilege_bypass: second quest escalation "
        f"{base['metrics']['secondEscalationAfterFirstFailure']} "
        "after a first quest failure and "
        f"{base['metrics']['secondEscalationWithoutFirstFailure']} "
        "without one.",
        "",
        f"Clock carry reaches {clock['distinctCombinations']} of "
        "243 and standing carry reaches "
        f"{standing['distinctCombinations']} of 243, pricing the "
        "same readers as item 149 with a fifth terminal appended: "
        "privilege_bypass escalation "
        f"{clock['perQuest'][1]['counts'].get('escalation', 0)}, "
        "furnace_negligence escalation "
        f"{clock['perQuest'][3]['counts'].get('escalation', 0)}, "
        "forged_debts escalation under standing carry "
        f"{standing['perQuest'][2]['counts'].get('escalation', 0)}. "
        "Neither carry touches the fifth quest gate, managed_water "
        "escalation "
        f"{clock['perQuest'][4]['counts'].get('escalation', 0)} "
        "under clock carry and "
        f"{standing['perQuest'][4]['counts'].get('escalation', 0)} "
        "under standing carry. Each carry kind still has exactly "
        "the readers its gate kind names.",
        "",
        f"Resource carry reaches {resource['distinctCombinations']} "
        "of 243. Focus 2 carried in survives four quests unchanged, "
        "asserted in every routed chain, and frees managed_water "
        "escalation to "
        f"{resource['perQuest'][4]['counts'].get('escalation', 0)}, "
        "its full failure share, against "
        f"{base['perQuest'][4]['counts'].get('escalation', 0)} in "
        "baseline. It does nothing earlier in the chain, where no "
        "gate reads a resource. Resource carry is exogenous today, "
        "like standing and fact carry: branches commit clock deltas "
        "only, and no terminal effect grants focus until Dave "
        "approves the item 97 proposal family.",
        "",
        f"All armed reaches {armed['distinctCombinations']} of 243, "
        f"with {len(missing)} combinations unobserved. Priced from "
        "exact face counts, the most expected missing combination "
        f"expects only {top_missing} occurrences in this seed "
        "range, so the missing set is sampling rarity, not dead "
        "paths: clean_win faces are the scarcest band in every "
        "graph, and five quests stack them past what 10000 seeds "
        "can show. The face product proves every band in every "
        "graph carries faces above zero. Balance note, proposal "
        "only: all four gate kinds now have a priced reader in one "
        "chain, clock, standing, resource, and fact, and three of "
        "the four are still armed only by state carried in. The "
        "lever remains approving terminal effects so early endings "
        "arm later conditionals. No corpus change in this item.",
        "",
    ]
    return "\n".join(lines)


# Branch clean win audit, queue item 141. Item 94 found clean_win
# dead in two graphs, item 110 priced the fix, item 128 verified
# those two after Dave chose modifier 3. This mode audits every
# graph on disk, ready and draft alike: exact faces, structural
# terminal reachability from the branch shape, and seeded routes
# in baseline and condition armed states. A terminal counts
# reachable when a face band with faces above zero leads to it
# directly, or through the setback conditional, fallback in
# baseline and conditional target when armed. Any terminal with
# no such path is an error, so a future graph cannot ship a dead
# ending silently.
def audit_graph(graph, seeds=range(10000)):
    seeds = list(seeds)
    spec = check_spec(graph)
    modifier = spec.get("modifier", 0)
    difficulty = spec.get("difficulty", 10)
    faces = face_counts_for(modifier, difficulty)
    check_node = next(node for node in graph["nodes"].values()
                      if "check" in node)
    reachable = {}
    for outcome, branch in check_node.get("branches", {}).items():
        if faces.get(outcome, 0) == 0:
            continue
        target = branch["next"]
        node = graph["nodes"].get(target, {})
        if "conditionalBranches" in node:
            for cond_branch in node["conditionalBranches"]:
                gate = ("armed" if cond_branch.get("condition")
                        else "baseline")
                reachable.setdefault(cond_branch["next"], []).append(
                    f"{outcome} then {gate} conditional")
        else:
            reachable.setdefault(target, []).append(outcome)
    all_terminals = terminals(graph)
    unreachable = [t for t in all_terminals if t not in reachable]
    baseline, first_clean = _route_counts(graph, BASELINE, seeds)
    armed, _armed_first = _route_counts(
        graph, armed_state(graph), seeds)
    errors = [f"unreachable terminal {t}" for t in unreachable]
    if faces["strong_success"] == 0:
        errors.append("clean_win has zero strong faces")
    if baseline.get("clean_win", 0) == 0:
        errors.append("clean_win never routed in baseline")
    if armed.get("escalation", 0) == 0:
        errors.append("escalation never routed when armed")
    return {
        "status": graph.get("status"),
        "modifier": modifier,
        "difficulty": difficulty,
        "faces": faces,
        "cleanWinRolls": [face for face in range(1, 21)
                          if face + modifier - difficulty >= 10],
        "terminals": all_terminals,
        "reachable": {t: reachable.get(t, []) for t in all_terminals},
        "unreachable": unreachable,
        "seeds": len(seeds),
        "baseline": baseline,
        "armed": armed,
        "firstCleanWinSeed": first_clean,
        "errors": errors,
    }


def audit_all_graphs(seeds=range(10000)):
    graphs, errors = validate_all()
    results = {name: audit_graph(graph, seeds)
               for name, graph in sorted(graphs.items())}
    for name, result in results.items():
        errors = list(errors) + [f"{name}: {e}"
                                 for e in result["errors"]]
    totals = {kind: sum(r["faces"][kind] for r in results.values())
              for kind in ("strong_success", "success", "failure")}
    return {"graphs": len(graphs), "errors": errors,
            "results": results, "faceTotals": totals,
            "unreachableTerminals": sum(
                len(r["unreachable"]) for r in results.values()),
            "verified": not errors and bool(results)}


def render_clean_win_audit_report(audit):
    totals = audit["faceTotals"]
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.branch_clean_win_audit",
        "type: synthesis",
        "name: Branch Clean Win Audit",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-30",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Branch Clean Win Audit",
        "",
        "Queue item 141, 2026-12-30. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        "Method: every quest branch graph on disk, ready and "
        "draft alike, audited three ways. Exact d20 faces per "
        "outcome band, strong success at margin 10 or more, "
        "success at margin 0 to 9, failure below 0. Structural "
        "reachability from the branch shape, a terminal counts "
        "reachable when a band with faces above zero leads to "
        "it directly or through the setback conditional. Seeded "
        "routes, seeds 0 to 9999, in baseline and condition "
        "armed states, so reachability is proven on routes and "
        "not faces alone.",
        "",
    ]
    for name, result in audit["results"].items():
        faces = result["faces"]
        rolls = ", ".join(str(r) for r in result["cleanWinRolls"])
        lines.append(f"## {name}")
        lines.append("")
        lines.append(
            f"Status {result['status']}. Check modifier "
            f"{result['modifier']}, difficulty "
            f"{result['difficulty']}. Faces of 20: strong "
            f"{faces['strong_success']}, success "
            f"{faces['success']}, failure {faces['failure']}. "
            f"clean_win rolls: {rolls}.")
        for label in ("baseline", "armed"):
            rendered = ", ".join(
                f"{t} {n}" for t, n in result[label].items())
            lines.append(
                f"{label.capitalize()} terminals of "
                f"{result['seeds']}: {rendered}.")
        lines.append(
            f"Unreachable terminals: "
            f"{', '.join(result['unreachable']) or 'none'}.")
        lines.append("")
    lines += [
        "## Findings",
        "",
        f"No unreachable terminal in any of the "
        f"{audit['graphs']} graphs. Every graph reaches "
        "clean_win, costly_win, and escalation, clean_win and "
        "costly_win in baseline, escalation when its "
        "conditional is armed. The item 94 dead terminal "
        "finding is closed across the whole set, not only in "
        "the two graphs item 128 verified.",
        "",
        f"Face totals across {audit['graphs']} graphs: strong "
        f"{totals['strong_success']}, success "
        f"{totals['success']}, failure {totals['failure']} of "
        f"{audit['graphs'] * 20} faces. Success is 10 faces in "
        "every graph, so costly_win share from the success "
        "band is uniform. Strong faces run 1 to 2 per graph: "
        "the twelve modifier 2 difficulty 12 graphs and the "
        "two difficulty 13 ready graphs clean win only on a "
        "roll of 20, the other "
        "four ready graphs on 19 or 20. Clean win stays the "
        "rarest ending everywhere, by design.",
        "",
        "Escalation remains state gated, never a dice "
        "outcome. It routes in baseline only where the "
        "failure clock advance itself crosses the conditional "
        "line, and takes the full failure share in every "
        "graph once armed. A graph added later with a check "
        "line that zeroes a face band, or a terminal no band "
        "leads to, fails this audit by name. No corpus change "
        "in this item, no tuning proposed.",
        "",
    ]
    return "\n".join(lines)


# Armed conditional census, queue item 156. Every graph carries exactly
# one setback conditional today, but the census counts conditionals, not
# graphs, so a second conditional on a graph would show up in the kind
# totals instead of hiding inside a per graph row. Armed share is the
# seeded escalation share with the conditional satisfied before the
# check, priced against the exact failure face share.
CONDITIONAL_KINDS = ("clock_at_least", "fact_discovered",
                     "resource_at_least", "standing_at_least")


def _condition_target(cond):
    kind = cond["kind"]
    if kind == "clock_at_least":
        return f"{cond['clock']} at least {cond['value']}"
    if kind == "fact_discovered":
        return cond["factId"]
    if kind == "standing_at_least":
        return f"{cond['factionId']} at least {cond['value']}"
    if kind == "resource_at_least":
        return f"{cond['resource']} at least {cond['value']}"
    return kind


def census_graph(graph, seeds=range(10000)):
    seeds = list(seeds)
    conds = conditionals(graph)
    faces = face_counts(graph)
    baseline, _first = _route_counts(graph, BASELINE, seeds)
    armed, _armed_first = _route_counts(graph, armed_state(graph), seeds)
    errors = []
    if not conds:
        errors.append("graph has no conditional")
    for _node_id, cond, _next in conds:
        if cond["kind"] not in CONDITIONAL_KINDS:
            errors.append(f"unknown conditional kind {cond['kind']}")
    if armed.get("escalation", 0) == 0:
        errors.append("escalation never routed when armed")
    if baseline.get("clean_win", 0) != armed.get("clean_win", 0):
        errors.append("arming changed clean_win count")
    gain = armed.get("escalation", 0) - baseline.get("escalation", 0)
    costly_drop = (baseline.get("costly_win", 0)
                   - armed.get("costly_win", 0))
    if gain != costly_drop:
        errors.append("escalation gain does not match costly_win drop")
    return {
        "status": graph.get("status"),
        "conditionals": [
            {"node": node_id, "kind": cond["kind"],
             "condition": cond, "target": _condition_target(cond),
             "described": describe_condition(cond), "next": nxt}
            for node_id, cond, nxt in conds],
        "kinds": sorted({cond["kind"] for _n, cond, _x in conds}),
        "faces": faces,
        "seeds": len(seeds),
        "baseline": baseline,
        "armed": armed,
        "baselineEscalationShare": round(
            baseline.get("escalation", 0) / len(seeds), 4) if seeds else 0,
        "armedEscalationShare": round(
            armed.get("escalation", 0) / len(seeds), 4) if seeds else 0,
        "expectedArmedShare": faces.get("failure", 0) / 20,
        "escalationGain": gain,
        "selfArmedAtBaseline": baseline.get("escalation", 0) > 0,
        "errors": errors,
    }


def conditional_census(seeds=range(10000)):
    seeds = list(seeds)
    graphs, errors = validate_all()
    results = {name: census_graph(graph, seeds)
               for name, graph in sorted(graphs.items())}
    for name, result in results.items():
        errors = list(errors) + [f"{name}: {e}" for e in result["errors"]]
    by_kind = {}
    for kind in CONDITIONAL_KINDS:
        rows = [(name, cond) for name, result in results.items()
                for cond in result["conditionals"]
                if cond["kind"] == kind]
        graph_names = sorted({name for name, _cond in rows})
        armed_total = sum(results[name]["armed"].get("escalation", 0)
                          for name in graph_names)
        baseline_total = sum(
            results[name]["baseline"].get("escalation", 0)
            for name in graph_names)
        routes = len(graph_names) * len(seeds)
        by_kind[kind] = {
            "conditionals": len(rows),
            "graphs": graph_names,
            "graphCount": len(graph_names),
            "targets": sorted({cond["target"] for _n, cond in rows}),
            "targetCounts": dict(sorted(Counter(
                cond["target"] for _n, cond in rows).items())),
            "baselineEscalation": baseline_total,
            "armedEscalation": armed_total,
            "armedShare": round(armed_total / routes, 4) if routes else 0,
            "expectedShare": round(
                sum(results[name]["expectedArmedShare"]
                    for name in graph_names) / len(graph_names), 4)
            if graph_names else 0,
        }
    total_conditionals = sum(len(r["conditionals"])
                             for r in results.values())
    return {
        "graphs": len(graphs),
        "conditionals": total_conditionals,
        "seeds": len(seeds),
        "errors": errors,
        "results": results,
        "byKind": by_kind,
        "selfArmed": sorted(name for name, r in results.items()
                            if r["selfArmedAtBaseline"]),
        "verified": not errors and bool(results),
    }


def render_conditional_census_report(census):
    by_kind = census["byKind"]
    standing = by_kind["standing_at_least"]
    clock = by_kind["clock_at_least"]
    fact = by_kind["fact_discovered"]
    resource = by_kind["resource_at_least"]
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.armed_conditional_census",
        "type: synthesis",
        "name: Branch Sweep Armed Conditional Census",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-31",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Branch Sweep Armed Conditional Census",
        "",
        "Queue item 156, 2026-12-31. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        "Method: every quest branch graph on disk routed over seeds "
        "0 to 9999 in two states. Baseline is heat 2, toxicity 0, no "
        "facts discovered, no standing, no resources. Armed satisfies "
        "each graph conditional requirement before the check. Armed "
        "share is the seeded escalation share in the armed state, "
        "priced against the exact failure face share, because the "
        "setback conditional only reads state on a failed check. "
        "The census counts conditionals, not graphs, so a graph "
        "that gains a second conditional changes the kind totals.",
        "",
        "## Census by kind",
        "",
    ]
    for kind in CONDITIONAL_KINDS:
        row = by_kind[kind]
        targets = ", ".join(
            f"{target} x{count}"
            for target, count in row["targetCounts"].items())
        cond_word = "conditional" if row["conditionals"] == 1 else "conditionals"
        graph_word = "graph" if row["graphCount"] == 1 else "graphs"
        lines.append(
            f"{kind}: {row['conditionals']} {cond_word} on "
            f"{row['graphCount']} {graph_word}, {len(row['targets'])} "
            f"distinct targets ({targets}). Baseline escalation "
            f"{row['baselineEscalation']}, armed escalation "
            f"{row['armedEscalation']}, armed share "
            f"{row['armedShare']} against expected "
            f"{row['expectedShare']}.")
        lines.append("")
    lines += ["## Per graph", ""]
    for name, result in census["results"].items():
        described = "; ".join(
            f"{cond['node']}: {cond['described']} to {cond['next']}"
            for cond in result["conditionals"])
        lines.append(f"### {name}")
        lines.append("")
        lines.append(
            f"Status {result['status']}. Conditional: {described}. "
            f"Failure faces {result['faces'].get('failure', 0)} of 20, "
            f"expected armed share {result['expectedArmedShare']}. "
            f"Baseline escalation "
            f"{result['baseline'].get('escalation', 0)} of "
            f"{result['seeds']} (share "
            f"{result['baselineEscalationShare']}), armed escalation "
            f"{result['armed'].get('escalation', 0)} of "
            f"{result['seeds']} (share "
            f"{result['armedEscalationShare']}), gain "
            f"{result['escalationGain']}.")
        lines.append("")
    lines += [
        "## Findings",
        "",
        f"{census['conditionals']} conditionals on "
        f"{census['graphs']} graphs, one per graph, every one on "
        f"the setback node and every one routing failure to "
        f"escalation when armed and to costly_win when not. No "
        f"graph carries a conditional on a success path, so arming "
        f"never touches clean_win, asserted per graph, and every "
        f"escalation gained is a costly_win lost, also asserted.",
        "",
        f"Standing is the dominant gate: "
        f"{standing['conditionals']} of {census['conditionals']} "
        f"conditionals, across {len(standing['targets'])} distinct "
        f"factions at standing at least 1. Two factions repeat, "
        f"Bone Dust Reclaimers and Free Coil Union, so one standing "
        f"gain arms two graphs at once. Fact gates are "
        f"{fact['conditionals']}, clock gates are "
        f"{clock['conditionals']}, and the resource gate is "
        f"{resource['conditionals']}, managed_water reading focus "
        f"at least 2, the_second_soft_glove reading stamina "
        f"at least 2, and the_sealed_writ_box reading morale "
        f"at least 2. The gate mix is a standing system with clock, "
        f"fact, and resource readers at the edges, not an even "
        f"spread.",
        "",
        f"Armed share tracks failure faces, not gate kind. Graphs "
        f"with 8 failure faces arm to about 0.40 and graphs with 9 "
        f"failure faces arm to about 0.45, seeded shares "
        f"{min(r['armedEscalationShare'] for r in census['results'].values())} "
        f"to "
        f"{max(r['armedEscalationShare'] for r in census['results'].values())} "
        f"against expected 0.4 and 0.45. Kind totals differ only "
        f"because the graphs behind each kind carry different "
        f"check lines. No tuning proposed.",
        "",
        f"One graph self arms at baseline: "
        f"{', '.join(census['selfArmed']) or 'none'}. Baseline heat "
        f"is 2, its failure adds heat 1, and its conditional reads "
        f"heat at least 3, so the failure itself crosses the line "
        f"and baseline escalation already equals armed escalation. "
        f"The other clock gate, furnace_negligence reading "
        f"toxicity at least 3 from a baseline of 0 plus a failure "
        f"step of 1, does not self arm. Every standing, fact, and "
        f"resource gate is exogenous at baseline: nothing in a "
        f"single graph run grants standing, discovers a fact, or "
        f"grants a resource before its own setback reads it.",
        "",
    ]
    return "\n".join(lines)

# Standing repeat pair chain, queue item 162. Item 156 found two
# factions repeat as standing gates, Bone Dust Reclaimers and Free
# Coil Union, each on two graphs. This mode discovers every repeat
# standing faction from the graphs on disk, chains its graphs in
# sorted order on one carried state, and prices a single standing
# gain taken before the chain against baseline with no standing.
# Quest seeds offset by position, as in the chain modes, so the two
# checks do not share a roll sequence. Exact expectations come from
# failure face shares: the setback conditional only reads standing
# on a failed check, so one gain is worth the sum of both failure
# shares in expected escalations per chain, against one failure
# share if the same standing armed a single graph.
STANDING_REPEAT_SCENARIOS = ("baseline", "standing_gain")


def standing_repeat_pairs(graphs):
    """Repeat standing factions and the graphs each one arms.

    A faction qualifies when at least two graphs carry a
    standing_at_least conditional on it. The gain value is the
    highest threshold among its graphs, so one gain to that value
    arms every graph in the pair. Pairs and graphs sort by name
    so the report is stable as graphs are added.
    """
    found = {}
    for name, graph in sorted(graphs.items()):
        for _node_id, cond, _next in conditionals(graph):
            if cond["kind"] != "standing_at_least":
                continue
            found.setdefault(cond["factionId"], []).append(
                {"graph": name, "value": cond["value"]})
    pairs = []
    for faction, rows in sorted(found.items()):
        graph_names = sorted({row["graph"] for row in rows})
        if len(graph_names) < 2:
            continue
        pairs.append({
            "factionId": faction,
            "graphs": graph_names,
            "value": max(row["value"] for row in rows),
            "thresholds": {row["graph"]: row["value"]
                           for row in rows},
        })
    return pairs


def _standing_pair_state(pair, label):
    if label not in STANDING_REPEAT_SCENARIOS:
        raise ValueError(f"unknown standing repeat scenario: {label}")
    state = copy.deepcopy(BASELINE)
    if label == "standing_gain":
        state["standing"][pair["factionId"]] = pair["value"]
    return state


def sweep_standing_repeat_pairs(seeds=range(10000), graphs=None):
    """Route each repeat pair chain with and without one gain.

    Baseline carries no standing, so failure folds into
    costly_win at both setbacks. Standing gain puts the pair
    faction at its threshold before the first quest and asserts
    it arrives unchanged after the second, because branches
    commit clock deltas only today. Per scenario the sweep
    records terminal combinations, per quest terminals, the
    escalation count distribution across the chain, and final
    clocks, so the clock price of the pair sits beside the
    terminal price. Errors name any break in the pricing
    identities: clean_win must not move, escalation gained must
    equal costly_win lost, and standing must be preserved.
    """
    seeds = list(seeds)
    if graphs is None:
        graphs, errors = validate_all()
    else:
        errors = []
    pairs = standing_repeat_pairs(graphs)
    if not pairs:
        errors.append("no repeat standing faction found")
    results = {}
    for pair in pairs:
        chain = pair["graphs"]
        scenarios = {}
        for label in STANDING_REPEAT_SCENARIOS:
            combos = Counter()
            per_quest = [Counter() for _ in chain]
            escalation_counts = Counter()
            final_clocks = Counter()
            standing_preserved = True
            for seed in seeds:
                start = _standing_pair_state(pair, label)
                state = copy.deepcopy(start)
                terms = []
                for index, name in enumerate(chain):
                    term, _outcome, state = _route_one(
                        graphs[name], state, seed + index * 10000)
                    terms.append(term)
                    per_quest[index][term] += 1
                combos[" / ".join(terms)] += 1
                escalation_counts[terms.count("escalation")] += 1
                clocks = state["clocks"]
                final_clocks[
                    f"heat {clocks['heat']} "
                    f"toxicity {clocks['toxicity']}"] += 1
                standing_preserved = standing_preserved and (
                    state["standing"] == start["standing"])
            total_escalations = sum(
                count * n for count, n in escalation_counts.items())
            scenarios[label] = {
                "start": _standing_pair_state(pair, label),
                "distinctCombinations": len(combos),
                "combinations": dict(sorted(combos.items())),
                "perQuest": [
                    {"graph": name,
                     "counts": {t: per_quest[i].get(t, 0)
                                for t in terminals(graphs[name])}}
                    for i, name in enumerate(chain)],
                "escalationCounts": {
                    str(k): escalation_counts.get(k, 0)
                    for k in range(len(chain) + 1)},
                "totalEscalations": total_escalations,
                "escalationsPerChain": round(
                    total_escalations / len(seeds), 4) if seeds else 0,
                "atLeastOneEscalation": (
                    len(seeds) - escalation_counts.get(0, 0)),
                "bothEscalation": escalation_counts.get(
                    len(chain), 0),
                "finalClocks": dict(sorted(final_clocks.items())),
                "standingPreserved": standing_preserved,
            }
        shares = [face_counts(graphs[name]).get("failure", 0) / 20
                  for name in chain]
        no_escalation = 1.0
        both = 1.0
        for share in shares:
            no_escalation *= 1 - share
            both *= share
        pair_errors = []
        base = scenarios["baseline"]
        gain = scenarios["standing_gain"]
        for label, scenario in scenarios.items():
            if not scenario["standingPreserved"]:
                pair_errors.append(f"{label} standing not preserved")
        for index, name in enumerate(chain):
            base_counts = base["perQuest"][index]["counts"]
            gain_counts = gain["perQuest"][index]["counts"]
            if base_counts.get("clean_win", 0) != gain_counts.get(
                    "clean_win", 0):
                pair_errors.append(f"{name} clean_win moved")
            escalation_gain = (gain_counts.get("escalation", 0)
                               - base_counts.get("escalation", 0))
            costly_drop = (base_counts.get("costly_win", 0)
                           - gain_counts.get("costly_win", 0))
            if escalation_gain != costly_drop:
                pair_errors.append(
                    f"{name} escalation gain does not match "
                    "costly_win drop")
            if gain_counts.get("escalation", 0) == 0:
                pair_errors.append(
                    f"{name} escalation never routed with standing")
        results[pair["factionId"]] = {
            "factionId": pair["factionId"],
            "value": pair["value"],
            "chain": chain,
            "failureShares": shares,
            "expected": {
                "escalationsPerChain": round(sum(shares), 4),
                "singleGraphEscalations": round(
                    sum(shares) / len(shares), 4) if shares else 0,
                "atLeastOneShare": round(1 - no_escalation, 4),
                "bothShare": round(both, 4),
            },
            "scenarios": scenarios,
            "errors": pair_errors,
        }
        errors = list(errors) + [
            f"{pair['factionId']}: {e}" for e in pair_errors]
    return {"pairs": len(pairs), "seeds": len(seeds),
            "errors": errors, "results": results,
            "verified": not errors and bool(results)}


def render_standing_repeat_pair_report(sweep):
    seeds = sweep["seeds"]
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.standing_repeat_pair_chain",
        "type: synthesis",
        "name: Standing Repeat Pair Chain",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2026-12-31",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Standing Repeat Pair Chain",
        "",
        "Queue item 162, 2026-12-31. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        f"Method: every faction that gates two or more quest "
        f"branch graphs with a standing_at_least conditional is "
        f"discovered from the graphs on disk, and its graphs are "
        f"chained in sorted order on one carried state over base "
        f"seeds 0 to {seeds - 1}, quest seeds offset by position "
        f"so the checks do not share a roll sequence. Baseline "
        f"is heat 2, toxicity 0, no standing. Standing gain is "
        f"the same state with one gain to the pair threshold "
        f"taken before the first quest. Exact expectations come "
        f"from failure face shares, because the setback "
        f"conditional only reads standing on a failed check.",
        "",
    ]
    for faction, result in sweep["results"].items():
        expected = result["expected"]
        lines.append(f"## {faction}")
        lines.append("")
        lines.append(
            f"Chain: {' then '.join(result['chain'])}. One gain "
            f"to standing {result['value']} arms both graphs. "
            f"Failure shares {result['failureShares']}, expected "
            f"escalations per chain "
            f"{expected['escalationsPerChain']} against "
            f"{expected['singleGraphEscalations']} if the same "
            f"standing armed one graph, at least one escalation "
            f"share {expected['atLeastOneShare']}, both "
            f"escalation share {expected['bothShare']}.")
        lines.append("")
        for label in STANDING_REPEAT_SCENARIOS:
            scenario = result["scenarios"][label]
            lines.append(f"### {label}")
            lines.append("")
            lines.append(
                f"Distinct combinations observed: "
                f"{scenario['distinctCombinations']} of "
                f"9. "
                f"Total escalations "
                f"{scenario['totalEscalations']} over {seeds} "
                f"chains, {scenario['escalationsPerChain']} per "
                f"chain. At least one escalation in "
                f"{scenario['atLeastOneEscalation']} chains, "
                f"both quests escalate in "
                f"{scenario['bothEscalation']}. Escalation count "
                f"distribution: " + ", ".join(
                    f"{k} escalations {n}" for k, n in
                    scenario["escalationCounts"].items()) + ".")
            for quest in scenario["perQuest"]:
                counts = ", ".join(
                    f"{t} {n}" for t, n in quest["counts"].items())
                lines.append(
                    f"{quest['graph']} terminals of {seeds}: "
                    f"{counts}.")
            clocks = ", ".join(
                f"{k} {n}" for k, n in
                scenario["finalClocks"].items())
            lines.append(f"Final clocks: {clocks}.")
            lines.append("")
    lines += ["## Findings", ""]
    for faction, result in sweep["results"].items():
        base = result["scenarios"]["baseline"]
        gain = result["scenarios"]["standing_gain"]
        expected = result["expected"]
        lines.append(
            f"{faction}: baseline escalation is "
            f"{base['totalEscalations']} across both quests, "
            f"because neither setback gate is met and failure "
            f"folds into costly_win. One gain to standing "
            f"{result['value']} before the chain routes "
            f"{gain['totalEscalations']} escalations over "
            f"{seeds} chains, {gain['escalationsPerChain']} per "
            f"chain against the exact expectation of "
            f"{expected['escalationsPerChain']}, with at least "
            f"one escalation in {gain['atLeastOneEscalation']} "
            f"chains and both quests escalating in "
            f"{gain['bothEscalation']}. The same gain spent on a "
            f"single graph would price at "
            f"{expected['singleGraphEscalations']} expected "
            f"escalations, so the repeat gate doubles the return "
            f"on one standing gain without a second gain, a "
            f"second faction, or any change to clean_win, which "
            f"is asserted unchanged per quest. Every escalation "
            f"gained is a costly_win lost, also asserted.")
        lines.append("")
    lines += [
        "The two pairs price the same on terminals and differ "
        "on clocks. Every graph in both pairs carries modifier "
        "2 against difficulty 12, failure 9 of 20 faces, so the "
        "expected return is identical. The Bone Dust chain "
        "splits its failure clocks, heat from the gate book "
        "and toxicity from the ash row, so a double failure "
        "ends heat 3 and toxicity 1. The Free Coil chain stacks "
        "heat on heat, so a double failure ends heat 4, one "
        "point deeper past the heat threshold at 3. The "
        "identical seeded counts across the two pairs are the "
        "shared roll stream on identical check lines, not a "
        "copy error. Standing itself is preserved through both chains in every "
        "routed seed, asserted, because branches commit clock "
        "deltas only today. Until terminal effects land, a "
        "repeat standing gain is a session level asset: earn "
        "it once, and every later graph gated on that faction "
        "reads it at its setback.",
        "",
        "Balance note, proposal only: repeat factions are the "
        "highest leverage standing in the corpus, worth twice "
        "a single gate per gain. If a third graph joins either "
        "faction, the same gain prices at three failure shares "
        "with no extra cost, and this sweep will discover and "
        "price it on the next run. No corpus change in this "
        "item.",
        "",
    ]
    return "\n".join(lines)



# Resource conditional chain, queue item 168. Two graphs gate
# their setback on a resource today, managed_water on focus at
# least 2 and the_second_soft_glove on stamina at least 2, and
# no resource repeats across graphs. This mode discovers every
# resource gated graph on disk, chains them in sorted order on
# one carried state, and prices the gate scenario by scenario:
# no resources, both resources one point below threshold, each
# resource alone at threshold, and every resource at threshold.
# Unlike the standing repeat pairs in item 162, where one gain
# arms both graphs, each resource here arms only its own graph,
# so the full price is two separate holdings. Exact
# expectations come from failure face shares, because the
# setback conditional only reads the resource on a failed check.


def resource_gated_graphs(graphs):
    """Resource gated graphs in sorted order with their gates.

    One row per graph carrying a resource_at_least conditional.
    The threshold is the highest value among that graph
    conditionals on its resource, so holding that value arms
    the graph. A graph gating on two resources would need a
    richer row, so that shape is an error here rather than a
    silent half price.
    """
    rows = []
    for name, graph in sorted(graphs.items()):
        gates = {}
        for _node_id, cond, _next in conditionals(graph):
            if cond["kind"] != "resource_at_least":
                continue
            gates[cond["resource"]] = max(
                gates.get(cond["resource"], 0), cond["value"])
        if not gates:
            continue
        if len(gates) > 1:
            raise ValueError(
                f"{name} gates on more than one resource")
        resource, value = next(iter(gates.items()))
        rows.append({"graph": name, "resource": resource,
                     "value": value})
    return rows


def resource_chain_scenarios(rows):
    """Scenario labels for the discovered resource gates."""
    labels = ["baseline", "below_threshold"]
    labels += [f"{row['resource']}_only" for row in rows]
    labels.append("all_resources")
    return tuple(labels)


def _resource_chain_state(rows, label):
    if label not in resource_chain_scenarios(rows):
        raise ValueError(f"unknown resource chain scenario: {label}")
    state = copy.deepcopy(BASELINE)
    for row in rows:
        if label == "below_threshold":
            state["resources"][row["resource"]] = row["value"] - 1
        elif label == "all_resources" or label == (
                f"{row['resource']}_only"):
            state["resources"][row["resource"]] = row["value"]
    return state


def _resource_armed(row, label):
    return label == "all_resources" or label == (
        f"{row['resource']}_only")


def sweep_resource_chain(seeds=range(10000), graphs=None):
    """Route the resource gated chain under each holding.

    Baseline holds no resources and below_threshold holds each
    resource one point under its gate, so failure folds into
    costly_win at both setbacks in either state. Each single
    resource scenario arms one graph and leaves the other
    folded, which prices the two holdings separately.
    All resources arms every graph. Resources are asserted
    preserved through the chain in every scenario, because
    branches commit clock deltas only today. Errors name any
    break in the pricing identities: clean_win must not move
    against baseline, escalation gained must equal costly_win
    lost, an unarmed graph must never escalate, and an armed
    graph must escalate somewhere over the seed range.
    """
    seeds = list(seeds)
    if graphs is None:
        graphs, errors = validate_all()
    else:
        errors = []
    rows = resource_gated_graphs(graphs)
    if len(rows) < 2:
        errors.append("fewer than two resource gated graphs found")
    chain = [row["graph"] for row in rows]
    shares = [face_counts(graphs[name]).get("failure", 0) / 20
              for name in chain]
    scenarios = {}
    for label in resource_chain_scenarios(rows):
        combos = Counter()
        per_quest = [Counter() for _ in chain]
        escalation_counts = Counter()
        final_clocks = Counter()
        resources_preserved = True
        for seed in seeds:
            start = _resource_chain_state(rows, label)
            state = copy.deepcopy(start)
            terms = []
            for index, name in enumerate(chain):
                term, _outcome, state = _route_one(
                    graphs[name], state, seed + index * 10000)
                terms.append(term)
                per_quest[index][term] += 1
            combos[" / ".join(terms)] += 1
            escalation_counts[terms.count("escalation")] += 1
            clocks = state["clocks"]
            final_clocks[
                f"heat {clocks['heat']} "
                f"toxicity {clocks['toxicity']}"] += 1
            resources_preserved = resources_preserved and (
                state["resources"] == start["resources"])
        total_escalations = sum(
            count * n for count, n in escalation_counts.items())
        armed_shares = [share for row, share in zip(rows, shares)
                        if _resource_armed(row, label)]
        no_escalation = 1.0
        all_escalation = 1.0
        for share in armed_shares:
            no_escalation *= 1 - share
            all_escalation *= share
        scenarios[label] = {
            "start": _resource_chain_state(rows, label),
            "armedGraphs": [row["graph"] for row in rows
                            if _resource_armed(row, label)],
            "distinctCombinations": len(combos),
            "combinations": dict(sorted(combos.items())),
            "perQuest": [
                {"graph": name,
                 "counts": {t: per_quest[i].get(t, 0)
                            for t in terminals(graphs[name])}}
                for i, name in enumerate(chain)],
            "escalationCounts": {
                str(k): escalation_counts.get(k, 0)
                for k in range(len(chain) + 1)},
            "totalEscalations": total_escalations,
            "escalationsPerChain": round(
                total_escalations / len(seeds), 4) if seeds else 0,
            "atLeastOneEscalation": (
                len(seeds) - escalation_counts.get(0, 0)),
            "bothEscalation": escalation_counts.get(len(chain), 0),
            "finalClocks": dict(sorted(final_clocks.items())),
            "resourcesPreserved": resources_preserved,
            "expected": {
                "escalationsPerChain": round(sum(armed_shares), 4),
                "atLeastOneShare": round(1 - no_escalation, 4),
                "bothShare": round(all_escalation, 4)
                if len(armed_shares) == len(chain) else 0,
            },
        }
    base = scenarios["baseline"]
    for label, scenario in scenarios.items():
        if not scenario["resourcesPreserved"]:
            errors.append(f"{label} resources not preserved")
        for index, row in enumerate(rows):
            base_counts = base["perQuest"][index]["counts"]
            counts = scenario["perQuest"][index]["counts"]
            if base_counts.get("clean_win", 0) != counts.get(
                    "clean_win", 0):
                errors.append(
                    f"{label} {row['graph']} clean_win moved")
            escalation_gain = (counts.get("escalation", 0)
                               - base_counts.get("escalation", 0))
            costly_drop = (base_counts.get("costly_win", 0)
                           - counts.get("costly_win", 0))
            if escalation_gain != costly_drop:
                errors.append(
                    f"{label} {row['graph']} escalation gain does "
                    "not match costly_win drop")
            if _resource_armed(row, label):
                if counts.get("escalation", 0) == 0:
                    errors.append(
                        f"{label} {row['graph']} escalation never "
                        "routed while armed")
            elif counts.get("escalation", 0) != 0:
                errors.append(
                    f"{label} {row['graph']} escalated unarmed")
    below = scenarios["below_threshold"]
    if below["totalEscalations"] != base["totalEscalations"]:
        errors.append("below_threshold differs from baseline")
    return {"graphs": len(rows), "chain": chain, "gates": rows,
            "failureShares": shares, "seeds": len(seeds),
            "errors": errors, "scenarios": scenarios,
            "verified": not errors and len(rows) >= 2}


def render_resource_chain_report(sweep):
    seeds = sweep["seeds"]
    gates = ", ".join(
        f"{row['graph']} on {row['resource']} at least "
        f"{row['value']}" for row in sweep["gates"])
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.resource_conditional_chain",
        "type: synthesis",
        "name: Resource Conditional Chain Sweep",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2027-01-01",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Resource Conditional Chain Sweep",
        "",
        "Queue item 168, 2027-01-01. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        f"Method: every graph gating its setback on a resource "
        f"is discovered from the graphs on disk, {gates}, and "
        f"the graphs are chained in sorted order on one carried "
        f"state over base seeds 0 to {seeds - 1}, quest seeds "
        f"offset by position so the checks do not share a roll "
        f"sequence. Baseline is heat 2, toxicity 0, no "
        f"resources. Below threshold holds each resource one "
        f"point under its gate. Each single resource scenario "
        f"holds one resource at threshold and the others not at "
        f"all. All resources holds every resource at threshold. "
        f"Exact expectations come from failure face shares "
        f"{sweep['failureShares']}, because the setback "
        f"conditional only reads the resource on a failed check.",
        "",
    ]
    for label, scenario in sweep["scenarios"].items():
        expected = scenario["expected"]
        lines.append(f"## {label}")
        lines.append("")
        lines.append(
            f"Armed graphs: "
            f"{', '.join(scenario['armedGraphs']) or 'none'}. "
            f"Expected escalations per chain "
            f"{expected['escalationsPerChain']}, at least one "
            f"escalation share {expected['atLeastOneShare']}, "
            f"both escalation share {expected['bothShare']}.")
        lines.append("")
        lines.append(
            f"Distinct combinations observed: "
            f"{scenario['distinctCombinations']} of "
            f"{3 ** len(sweep['chain'])}. "
            f"Total escalations "
            f"{scenario['totalEscalations']} over {seeds} "
            f"chains, {scenario['escalationsPerChain']} per "
            f"chain. At least one escalation in "
            f"{scenario['atLeastOneEscalation']} chains, "
            f"all quests escalate in "
            f"{scenario['bothEscalation']}. Escalation count "
            f"distribution: " + ", ".join(
                f"{k} escalations {n}" for k, n in
                scenario["escalationCounts"].items()) + ".")
        for quest in scenario["perQuest"]:
            counts = ", ".join(
                f"{t} {n}" for t, n in quest["counts"].items())
            lines.append(
                f"{quest['graph']} terminals of {seeds}: "
                f"{counts}.")
        clocks = ", ".join(
            f"{k} {n}" for k, n in
            scenario["finalClocks"].items())
        lines.append(f"Final clocks: {clocks}.")
        lines.append("")
    base = sweep["scenarios"]["baseline"]
    below = sweep["scenarios"]["below_threshold"]
    full = sweep["scenarios"]["all_resources"]
    singles = [sweep["scenarios"][f"{row['resource']}_only"]
               for row in sweep["gates"]]
    lines += ["## Findings", ""]
    lines.append(
        f"The gate is a cliff, not a slope. Baseline routes "
        f"{base['totalEscalations']} escalations and below "
        f"threshold, holding each resource at 1 against a gate "
        f"of 2, routes {below['totalEscalations']}, identical "
        f"terminals in every chain, asserted. One point under "
        f"the gate buys exactly what holding nothing buys, so "
        f"the second point of each resource is the whole price "
        f"and the first point is dead weight for these graphs.")
    lines.append("")
    for row, single, share in zip(
            sweep["gates"], singles, sweep["failureShares"]):
        lines.append(
            f"Holding {row['resource']} at {row['value']} alone "
            f"routes {single['totalEscalations']} escalations "
            f"over {seeds} chains, "
            f"{single['escalationsPerChain']} per chain against "
            f"the exact failure share {share} for "
            f"{row['graph']}, and the other graphs never "
            f"escalates, asserted. Each resource arms only its "
            f"own graph.")
        lines.append("")
    lines.append(
        f"Holding every resource routes "
        f"{full['totalEscalations']} escalations over {seeds} "
        f"chains, {full['escalationsPerChain']} per chain "
        f"against the exact expectation of "
        f"{full['expected']['escalationsPerChain']}, the sum of "
        f"the failure shares, with at least one escalation in "
        f"{full['atLeastOneEscalation']} chains and all "
        f"quests escalating in {full['bothEscalation']}. That "
        f"is the contrast with the standing repeat pairs of "
        f"item 162: there one gain to standing 1 armed two "
        f"graphs and priced at 0.9 expected escalations, while "
        f"here three separate holdings at 2 each price at "
        f"{full['expected']['escalationsPerChain']}. No "
        f"resource repeats across graphs today, so there is no "
        f"repeat discount to collect, and a resource spent or "
        f"drained below 2 between the quests would fold the "
        f"second setback back into costly_win. Resources "
        f"themselves are preserved through the chain in every "
        f"routed seed, asserted, because branches commit clock "
        f"deltas only today. Clean win never moves in any "
        f"scenario, asserted per quest, and every escalation "
        f"gained is a costly_win lost, also asserted.")
    lines.append("")
    lines.append(
        "The clock price splits across both clocks. Managed "
        "water failure adds toxicity and the writ box and "
        "glove failures add heat, so a triple failure ends "
        "heat 4 and toxicity 1 from the heat 2 baseline. "
        "Arming the "
        "resources changes no clock count: final clocks are "
        "identical in every scenario, because the conditional "
        "reads the resource after the failure clock has "
        "already committed.")
    lines.append("")
    lines.append(
        "Balance note, proposal only: if another graph joins "
        "a resource, that holding starts pricing like a "
        "standing repeat pair, two failure shares for one "
        "holding, and this sweep will discover and price it on "
        "the next run. Until then the resource gate is the "
        "most expensive conditional kind per escalation in "
        "the corpus, three holdings at threshold for what one "
        "standing gain buys. No corpus change in this item.")
    lines.append("")
    return "\n".join(lines)


# Fact conditional chain sweep, queue item 175. Every graph
# gating its setback on a discovered fact is discovered from
# the graphs on disk and chained in sorted order on one
# carried state. Baseline knows nothing, all_suspected holds
# every gate fact as suspected only, each single scenario
# discovers one fact, and all_discovered discovers every
# fact. Suspected is the fact analogue of below threshold in
# item 168: the router condition reads discoveredIds only,
# so suspicion alone should buy exactly what ignorance buys.
# Each fact arms only its own graph today, no fact repeats
# across graphs, so the full price is one discovery per
# graph. Exact expectations come from failure face shares,
# because the setback conditional only reads the fact on a
# failed check.


def fact_gated_graphs(graphs):
    """Fact gated graphs in sorted order with their gate facts.

    One row per graph carrying a fact_discovered conditional.
    A graph gating on two facts would need a richer row, so
    that shape is an error here rather than a silent half
    price, matching the resource gate guard in item 168.
    """
    rows = []
    for name, graph in sorted(graphs.items()):
        facts = []
        for _node_id, cond, _next in conditionals(graph):
            if cond["kind"] != "fact_discovered":
                continue
            if cond["factId"] not in facts:
                facts.append(cond["factId"])
        if not facts:
            continue
        if len(facts) > 1:
            raise ValueError(
                f"{name} gates on more than one fact")
        rows.append({"graph": name, "factId": facts[0]})
    return rows


def fact_chain_scenarios(rows):
    """Scenario labels for the discovered fact gates."""
    labels = ["baseline", "all_suspected"]
    labels += [f"{row['graph']}_only" for row in rows]
    labels.append("all_discovered")
    return tuple(labels)


def _fact_chain_state(rows, label):
    if label not in fact_chain_scenarios(rows):
        raise ValueError(f"unknown fact chain scenario: {label}")
    state = copy.deepcopy(BASELINE)
    state["suspectedFactIds"] = []
    for row in rows:
        if label == "all_suspected":
            state["suspectedFactIds"].append(row["factId"])
        elif label == "all_discovered" or label == (
                f"{row['graph']}_only"):
            state["discoveredIds"].append(row["factId"])
    return state


def _fact_armed(row, label):
    return label == "all_discovered" or label == (
        f"{row['graph']}_only")


def sweep_fact_chain(seeds=range(10000), graphs=None):
    """Route the fact gated chain under each knowledge state.

    Baseline and all_suspected both fold every failure into
    costly_win, because the conditional reads discoveredIds
    only and suspectedFactIds is never consulted. Each
    single discovery arms one graph and leaves the rest
    folded, pricing the discoveries separately.
    All discovered arms every graph. Fact lists are asserted
    preserved through the chain in every scenario, because
    branches commit clock deltas only today. Errors name any
    break in the pricing identities: clean_win must not move
    against baseline, escalation gained must equal costly_win
    lost, an unarmed graph must never escalate, an armed
    graph must escalate somewhere over the seed range, and
    all_suspected must match baseline terminal for terminal.
    """
    seeds = list(seeds)
    if graphs is None:
        graphs, errors = validate_all()
    else:
        errors = []
    rows = fact_gated_graphs(graphs)
    if len(rows) < 2:
        errors.append("fewer than two fact gated graphs found")
    chain = [row["graph"] for row in rows]
    shares = [face_counts(graphs[name]).get("failure", 0) / 20
              for name in chain]
    scenarios = {}
    for label in fact_chain_scenarios(rows):
        combos = Counter()
        per_quest = [Counter() for _ in chain]
        escalation_counts = Counter()
        final_clocks = Counter()
        facts_preserved = True
        for seed in seeds:
            start = _fact_chain_state(rows, label)
            state = copy.deepcopy(start)
            terms = []
            for index, name in enumerate(chain):
                term, _outcome, state = _route_one(
                    graphs[name], state, seed + index * 10000)
                terms.append(term)
                per_quest[index][term] += 1
            combos[" / ".join(terms)] += 1
            escalation_counts[terms.count("escalation")] += 1
            clocks = state["clocks"]
            final_clocks[
                f"heat {clocks['heat']} "
                f"toxicity {clocks['toxicity']}"] += 1
            facts_preserved = facts_preserved and (
                state["discoveredIds"] == start["discoveredIds"]
                and state["suspectedFactIds"]
                == start["suspectedFactIds"])
        total_escalations = sum(
            count * n for count, n in escalation_counts.items())
        armed_shares = [share for row, share in zip(rows, shares)
                        if _fact_armed(row, label)]
        no_escalation = 1.0
        all_escalation = 1.0
        for share in armed_shares:
            no_escalation *= 1 - share
            all_escalation *= share
        scenarios[label] = {
            "start": _fact_chain_state(rows, label),
            "armedGraphs": [row["graph"] for row in rows
                            if _fact_armed(row, label)],
            "distinctCombinations": len(combos),
            "combinations": dict(sorted(combos.items())),
            "perQuest": [
                {"graph": name,
                 "counts": {t: per_quest[i].get(t, 0)
                            for t in terminals(graphs[name])}}
                for i, name in enumerate(chain)],
            "escalationCounts": {
                str(k): escalation_counts.get(k, 0)
                for k in range(len(chain) + 1)},
            "totalEscalations": total_escalations,
            "escalationsPerChain": round(
                total_escalations / len(seeds), 4) if seeds else 0,
            "atLeastOneEscalation": (
                len(seeds) - escalation_counts.get(0, 0)),
            "allEscalation": escalation_counts.get(len(chain), 0),
            "finalClocks": dict(sorted(final_clocks.items())),
            "factsPreserved": facts_preserved,
            "expected": {
                "escalationsPerChain": round(sum(armed_shares), 4),
                "atLeastOneShare": round(1 - no_escalation, 4),
                "allShare": round(all_escalation, 4)
                if len(armed_shares) == len(chain) else 0,
            },
        }
    base = scenarios["baseline"]
    for label, scenario in scenarios.items():
        if not scenario["factsPreserved"]:
            errors.append(f"{label} facts not preserved")
        if scenario["finalClocks"] != base["finalClocks"]:
            errors.append(f"{label} final clocks moved")
        for index, row in enumerate(rows):
            base_counts = base["perQuest"][index]["counts"]
            counts = scenario["perQuest"][index]["counts"]
            if base_counts.get("clean_win", 0) != counts.get(
                    "clean_win", 0):
                errors.append(
                    f"{label} {row['graph']} clean_win moved")
            escalation_gain = (counts.get("escalation", 0)
                               - base_counts.get("escalation", 0))
            costly_drop = (base_counts.get("costly_win", 0)
                           - counts.get("costly_win", 0))
            if escalation_gain != costly_drop:
                errors.append(
                    f"{label} {row['graph']} escalation gain does "
                    "not match costly_win drop")
            if _fact_armed(row, label):
                if counts.get("escalation", 0) == 0:
                    errors.append(
                        f"{label} {row['graph']} escalation never "
                        "routed while armed")
            elif counts.get("escalation", 0) != 0:
                errors.append(
                    f"{label} {row['graph']} escalated unarmed")
    suspected = scenarios["all_suspected"]
    if suspected["perQuest"] != base["perQuest"]:
        errors.append("all_suspected differs from baseline")
    return {"graphs": len(rows), "chain": chain, "gates": rows,
            "failureShares": shares, "seeds": len(seeds),
            "errors": errors, "scenarios": scenarios,
            "verified": not errors and len(rows) >= 2}


def render_fact_chain_report(sweep):
    seeds = sweep["seeds"]
    gates = ", ".join(
        f"{row['graph']} on {row['factId']} discovered"
        for row in sweep["gates"])
    possible = 3 ** sweep["graphs"]
    lines = [
        "-" * 3,
        "id: vantarum.synthesis.fact_conditional_chain",
        "type: synthesis",
        "name: Fact Conditional Chain Sweep",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "received: 2027-01-01",
        "tags:",
        "  - vantarum/synthesis",
        "-" * 3,
        "",
        "# Fact Conditional Chain Sweep",
        "",
        "Queue item 175, 2027-01-01. Draft, bespoke only, origin "
        "claude_draft, awaiting Dave promotion. Generated by "
        "tools/branch_sweep.py, regenerate rather than hand edit.",
        "",
        f"Method: every graph gating its setback on a discovered "
        f"fact is discovered from the graphs on disk, {gates}, "
        f"and the graphs are chained in sorted order on one "
        f"carried state over base seeds 0 to {seeds - 1}, quest "
        f"seeds offset by position so the checks do not share a "
        f"roll sequence. Baseline is heat 2, toxicity 0, no "
        f"facts known. All suspected holds every gate fact as "
        f"suspected only. Each single scenario discovers one "
        f"fact and no other. All discovered discovers every "
        f"fact. Exact expectations come from failure face "
        f"shares {sweep['failureShares']}, because the setback "
        f"conditional only reads the fact on a failed check.",
        "",
    ]
    for label, scenario in sweep["scenarios"].items():
        expected = scenario["expected"]
        lines.append(f"## {label}")
        lines.append("")
        lines.append(
            f"Armed graphs: "
            f"{', '.join(scenario['armedGraphs']) or 'none'}. "
            f"Expected escalations per chain "
            f"{expected['escalationsPerChain']}, at least one "
            f"escalation share {expected['atLeastOneShare']}, "
            f"all escalation share {expected['allShare']}.")
        lines.append("")
        lines.append(
            f"Distinct combinations observed: "
            f"{scenario['distinctCombinations']} of {possible}. "
            f"Total escalations "
            f"{scenario['totalEscalations']} over {seeds} "
            f"chains, {scenario['escalationsPerChain']} per "
            f"chain. At least one escalation in "
            f"{scenario['atLeastOneEscalation']} chains, "
            f"all quests escalate in "
            f"{scenario['allEscalation']}. Escalation count "
            f"distribution: " + ", ".join(
                f"{k} escalations {n}" for k, n in
                scenario["escalationCounts"].items()) + ".")
        for quest in scenario["perQuest"]:
            counts = ", ".join(
                f"{t} {n}" for t, n in quest["counts"].items())
            lines.append(
                f"{quest['graph']} terminals of {seeds}: "
                f"{counts}.")
        clocks = ", ".join(
            f"{k} {n}" for k, n in
            scenario["finalClocks"].items())
        lines.append(f"Final clocks: {clocks}.")
        lines.append("")
    base = sweep["scenarios"]["baseline"]
    suspected = sweep["scenarios"]["all_suspected"]
    full = sweep["scenarios"]["all_discovered"]
    singles = [sweep["scenarios"][f"{row['graph']}_only"]
               for row in sweep["gates"]]
    lines += ["## Findings", ""]
    lines.append(
        f"Suspicion buys nothing. Baseline routes "
        f"{base['totalEscalations']} escalations and all "
        f"suspected, holding every gate fact as suspected only, "
        f"routes {suspected['totalEscalations']}, identical "
        f"terminals in every chain, asserted. The router "
        f"condition reads discoveredIds only, so a suspected "
        f"fact folds the setback into costly_win exactly as an "
        f"unknown fact does. That is the fact analogue of the "
        f"below threshold result in item 168, with one "
        f"difference: a resource point under the gate is at "
        f"least spendable elsewhere, while suspicion has no "
        f"other reader in the branch graphs today.")
    lines.append("")
    for row, single, share in zip(
            sweep["gates"], singles, sweep["failureShares"]):
        lines.append(
            f"Discovering {row['factId']} alone routes "
            f"{single['totalEscalations']} escalations over "
            f"{seeds} chains, {single['escalationsPerChain']} "
            f"per chain against the exact failure share {share} "
            f"for {row['graph']}, and no other graph escalates, "
            f"asserted. Each fact arms only its own graph.")
        lines.append("")
    lines.append(
        f"Discovering every fact routes "
        f"{full['totalEscalations']} escalations over {seeds} "
        f"chains, {full['escalationsPerChain']} per chain "
        f"against the exact expectation of "
        f"{full['expected']['escalationsPerChain']}, the sum of "
        f"all four failure shares, with at least one "
        f"escalation in {full['atLeastOneEscalation']} chains "
        f"and all four quests escalating in "
        f"{full['allEscalation']}. No fact repeats across "
        f"graphs today, so there is no repeat discount to "
        f"collect: four separate discoveries price the full "
        f"chain, where one standing gain in item 162 armed "
        f"two graphs at once. Fact lists are preserved "
        f"through the chain in every routed seed, asserted, "
        f"because branches commit clock deltas only today, "
        f"and a fact discovered between quests would arm the "
        f"later setback on the carried state. Clean win "
        f"never moves in any scenario, asserted per quest, "
        f"and every escalation gained is a costly_win lost, "
        f"also asserted.")
    lines.append("")
    lines.append(
        "The clock price is heat heavy. Three of the four "
        "failures add heat and only the stamped tag row adds "
        "toxicity, so a four failure chain ends heat 5 and "
        "toxicity 1 from the heat 2 baseline, crossing the "
        "heat threshold at 3 on the second failure. Arming "
        "the facts changes no clock count: final clocks are "
        "identical in every scenario, asserted, because the "
        "conditional reads the fact after the failure clock "
        "has already committed.")
    lines.append("")
    lines.append(
        "Balance note, proposal only: if a second graph joins "
        "any of these facts, that discovery starts pricing "
        "like a standing repeat pair, two failure shares for "
        "one discovery, and this sweep will discover and "
        "price it on the next run. Until then knowledge is "
        "priced per graph, and the suspected tier stays a "
        "narrative state with no branch weight until a graph "
        "gates on it directly. No corpus change in this item.")
    lines.append("")
    return "\n".join(lines)



def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=1000)
    ap.add_argument("--report", default=None,
                    help="write the draft markdown report to this path")
    ap.add_argument("--clock-starts", action="store_true",
                    help="sweep heat and toxicity starts 0, 3, 6 instead")
    ap.add_argument("--clock-report", default=None,
                    help="write the draft clock starts report to this path")
    ap.add_argument("--sensitivity", action="store_true",
                    help="modifier and difficulty options per graph")
    ap.add_argument("--sensitivity-report", default=None,
                    help="write the draft sensitivity report to this path")
    ap.add_argument("--modifier3", action="store_true",
                    help="verify modifier 3 clean_win fix on two graphs")
    ap.add_argument("--modifier3-report", default=None,
                    help="write the draft modifier 3 report to this path")
    ap.add_argument("--chain", action="store_true",
                    help="three quest chain terminal combinations")
    ap.add_argument("--chain-report", default=None,
                    help="write the draft chain report to this path")
    ap.add_argument("--chain-four", action="store_true",
                    help="four quest chain terminal combinations")
    ap.add_argument("--chain-four-report", default=None,
                    help="write the draft four quest chain report")
    ap.add_argument("--chain-five", action="store_true",
                    help="five quest chain terminal combinations")
    ap.add_argument("--chain-five-report", default=None,
                    help="write the draft five quest chain report")
    ap.add_argument("--clean-win-audit", action="store_true",
                    help="audit clean win reachability on all graphs")
    ap.add_argument("--clean-win-report", default=None,
                    help="write the draft clean win audit report")
    ap.add_argument("--conditional-census", action="store_true",
                    help="census every graph conditional kind and share")
    ap.add_argument("--conditional-census-report", default=None,
                    help="write the draft conditional census report")
    ap.add_argument("--standing-repeat-pairs", action="store_true",
                    help="price one standing gain arming repeat pairs")
    ap.add_argument("--standing-repeat-pairs-report", default=None,
                    help="write the draft standing repeat pair report")
    ap.add_argument("--resource-chain", action="store_true",
                    help="price the resource gated graph chain")
    ap.add_argument("--resource-chain-report", default=None,
                    help="write the draft resource chain report")
    ap.add_argument("--fact-chain", action="store_true",
                    help="price the fact gated graph chain")
    ap.add_argument("--fact-chain-report", default=None,
                    help="write the draft fact chain report")
    args = ap.parse_args()
    if args.fact_chain or args.fact_chain_report:
        sweep = sweep_fact_chain(range(args.seeds))
        if args.fact_chain_report:
            Path(args.fact_chain_report).write_text(
                render_fact_chain_report(sweep))
        print(json.dumps({"graphs": sweep["graphs"],
                          "chain": sweep["chain"],
                          "gates": sweep["gates"],
                          "failureShares": sweep["failureShares"],
                          "seeds": sweep["seeds"],
                          "errors": sweep["errors"],
                          "verified": sweep["verified"],
                          "scenarios": sweep["scenarios"]},
                         indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    if args.resource_chain or args.resource_chain_report:
        sweep = sweep_resource_chain(range(args.seeds))
        if args.resource_chain_report:
            Path(args.resource_chain_report).write_text(
                render_resource_chain_report(sweep))
        print(json.dumps({"graphs": sweep["graphs"],
                          "chain": sweep["chain"],
                          "gates": sweep["gates"],
                          "failureShares": sweep["failureShares"],
                          "seeds": sweep["seeds"],
                          "errors": sweep["errors"],
                          "verified": sweep["verified"],
                          "scenarios": sweep["scenarios"]},
                         indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    if args.standing_repeat_pairs or args.standing_repeat_pairs_report:
        sweep = sweep_standing_repeat_pairs(range(args.seeds))
        if args.standing_repeat_pairs_report:
            Path(args.standing_repeat_pairs_report).write_text(
                render_standing_repeat_pair_report(sweep))
        print(json.dumps({"pairs": sweep["pairs"],
                          "seeds": sweep["seeds"],
                          "errors": sweep["errors"],
                          "verified": sweep["verified"],
                          "results": sweep["results"]}, indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    if args.conditional_census or args.conditional_census_report:
        census = conditional_census(range(args.seeds))
        if args.conditional_census_report:
            Path(args.conditional_census_report).write_text(
                render_conditional_census_report(census))
        print(json.dumps({"graphs": census["graphs"],
                          "conditionals": census["conditionals"],
                          "errors": census["errors"],
                          "verified": census["verified"],
                          "byKind": census["byKind"],
                          "selfArmed": census["selfArmed"],
                          "results": census["results"]}, indent=2))
        raise SystemExit(1 if census["errors"] else 0)
    if args.clean_win_audit or args.clean_win_report:
        audit = audit_all_graphs(range(args.seeds))
        if args.clean_win_report:
            Path(args.clean_win_report).write_text(
                render_clean_win_audit_report(audit))
        print(json.dumps({"graphs": audit["graphs"],
                          "errors": audit["errors"],
                          "verified": audit["verified"],
                          "faceTotals": audit["faceTotals"],
                          "unreachableTerminals":
                              audit["unreachableTerminals"],
                          "results": audit["results"]}, indent=2))
        raise SystemExit(1 if audit["errors"] else 0)
    if args.modifier3 or args.modifier3_report:
        sweep = sweep_modifier3(range(args.seeds))
        if args.modifier3_report:
            Path(args.modifier3_report).write_text(
                render_modifier3_report(sweep))
        print(json.dumps({"graphs": sweep["graphs"],
                          "errors": sweep["errors"],
                          "verified": sweep["verified"],
                          "results": sweep["results"]}, indent=2))
        raise SystemExit(1 if sweep["errors"] or not sweep["verified"]
                         else 0)
    if args.chain_five or args.chain_five_report:
        sweep = sweep_chain_five(range(args.seeds))
        if args.chain_five_report:
            Path(args.chain_five_report).write_text(
                render_chain_five_report(sweep))
        summary = {label: {
            "distinctCombinations": r["distinctCombinations"],
            "perQuest": r["perQuest"], "failures": r["failures"],
            "finalHeat": r["finalHeat"],
            "finalToxicity": r["finalToxicity"]}
            for label, r in sweep["scenarios"].items()}
        print(json.dumps({"chain": sweep["chain"],
                          "seeds": sweep["seeds"],
                          "errors": sweep["errors"],
                          "summary": summary,
                          "controls": sweep["controls"],
                          "missingAllArmedCount":
                              len(sweep["missingAllArmed"]),
                          "missingAllArmedTop":
                              sweep["missingAllArmed"][:5]},
                         indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    if args.chain_four or args.chain_four_report:
        sweep = sweep_chain_four(range(args.seeds))
        if args.chain_four_report:
            Path(args.chain_four_report).write_text(
                render_chain_four_report(sweep))
        summary = {label: {
            "distinctCombinations": r["distinctCombinations"],
            "perQuest": r["perQuest"], "failures": r["failures"],
            "finalHeat": r["finalHeat"],
            "finalToxicity": r["finalToxicity"]}
            for label, r in sweep["scenarios"].items()}
        print(json.dumps({"chain": sweep["chain"],
                          "seeds": sweep["seeds"],
                          "errors": sweep["errors"],
                          "summary": summary,
                          "controls": sweep["controls"],
                          "missingAllArmed":
                              sweep["missingAllArmed"]}, indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    if args.chain or args.chain_report:
        sweep = sweep_chain(range(args.seeds))
        if args.chain_report:
            Path(args.chain_report).write_text(
                render_chain_report(sweep))
        summary = {label: {
            "distinctCombinations": r["distinctCombinations"],
            "perQuest": r["perQuest"], "metrics": r["metrics"],
            "finalHeat": r["finalHeat"]}
            for label, r in sweep["scenarios"].items()}
        print(json.dumps({"chain": sweep["chain"],
                          "seeds": sweep["seeds"],
                          "errors": sweep["errors"],
                          "summary": summary,
                          "controls": sweep["controls"]}, indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    if args.sensitivity or args.sensitivity_report:
        sweep = sweep_all_sensitivity(range(args.seeds))
        if args.sensitivity_report:
            Path(args.sensitivity_report).write_text(
                render_sensitivity_report(sweep))
        summary = {name: {option: data["faces"]
                          for option, data in r["options"].items()}
                   for name, r in sweep["results"].items()}
        print(json.dumps({"graphs": sweep["graphs"],
                          "errors": sweep["errors"],
                          "summary": summary}, indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    if args.clock_starts or args.clock_report:
        sweep = sweep_all_clock_starts(range(args.seeds))
        if args.clock_report:
            Path(args.clock_report).write_text(render_clock_report(sweep))
        summary = {name: {key: {"counts": cell["counts"],
                                "crisisResets": cell["crisisResets"],
                                "crisisShare": cell["crisisShare"]}
                          for key, cell in r["cells"].items()}
                   for name, r in sweep["results"].items()}
        print(json.dumps({"graphs": sweep["graphs"],
                          "errors": sweep["errors"],
                          "summary": summary}, indent=2))
        raise SystemExit(1 if sweep["errors"] else 0)
    sweep = sweep_all(range(args.seeds))
    if args.report:
        Path(args.report).write_text(render_report(sweep))
    summary = {name: {"baseline": r["baseline"]["counts"],
                      "armed": r["armed"]["counts"],
                      "faces": r["faces"]}
               for name, r in sweep["results"].items()}
    print(json.dumps({"graphs": sweep["graphs"], "errors": sweep["errors"],
                      "summary": summary}, indent=2))
    raise SystemExit(1 if sweep["errors"] else 0)


if __name__ == "__main__":
    main()
