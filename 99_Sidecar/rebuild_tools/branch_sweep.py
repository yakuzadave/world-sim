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
import argparse, copy, json
from collections import Counter
from pathlib import Path

from quest_branches import load_graphs, validate_all
from story_router import route

ROOT = Path(__file__).resolve().parent.parent
BASELINE = {"clocks": {"heat": 2, "toxicity": 0}, "discoveredIds": [],
            "standing": {}, "resources": {}}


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=1000)
    ap.add_argument("--report", default=None,
                    help="write the draft markdown report to this path")
    args = ap.parse_args()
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
