"""Load and validate quest branch graph data files.

Graphs live in corpus/06_Campaigns/QuestBranches as JSON, one per quest,
each with its own quest_branch ID distinct from the parent quest ID.
Each graph is draft, bespoke only, origin claude_draft, until Dave
promotes it. A promoted graph is ready with a promoted date and export
voyage and bespoke both true, naming it for the export bundle work in
queue item 89. Validation checks lifecycle consistency plus structure:
start node, branch outcomes, conditional kinds, reachable nodes,
terminal text. Routing itself stays in story_router.route.
"""
import argparse, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRANCH_DIR = ROOT / "corpus/06_Campaigns/QuestBranches"
OUTCOMES = {"strong_success", "success", "failure"}
CONDITION_KINDS = {"clock_at_least", "fact_discovered",
                   "standing_at_least", "resource_at_least"}

def load_graphs(branch_dir=BRANCH_DIR):
    graphs = {}
    for path in sorted(Path(branch_dir).glob("*.json")):
        graphs[path.stem] = json.loads(path.read_text())
    return graphs

def validate_graph(name, graph):
    errors = []
    if graph.get("questId") != f"quest.{name}":
        errors.append(f"{name}: questId does not match file name")
    if graph.get("id") != f"quest_branch.{name}":
        errors.append(f"{name}: id does not match file name")
    if graph.get("origin") != "claude_draft":
        errors.append(f"{name}: origin stays claude_draft as provenance")
    export = graph.get("export") or {}
    if graph.get("status") == "draft":
        if export.get("voyage") or not export.get("bespoke"):
            errors.append(f"{name}: draft graphs are bespoke only")
        if graph.get("promoted"):
            errors.append(f"{name}: draft graphs carry no promoted date")
    elif graph.get("status") == "ready":
        if not graph.get("promoted"):
            errors.append(f"{name}: ready graphs need a promoted date")
        if not export.get("voyage") or not export.get("bespoke"):
            errors.append(f"{name}: ready graphs export voyage and bespoke")
    else:
        errors.append(f"{name}: status must be draft or ready")
    nodes = graph.get("nodes", {})
    start = graph.get("start")
    if start not in nodes:
        errors.append(f"{name}: start node missing")
        return errors
    reachable = set()
    stack = [start]
    while stack:
        node_id = stack.pop()
        if node_id in reachable or node_id not in nodes:
            continue
        reachable.add(node_id)
        node = nodes[node_id]
        targets = [b.get("next") for b in node.get("branches", {}).values()]
        targets += [b.get("next") for b in node.get("conditionalBranches", [])]
        stack.extend(t for t in targets if t)
    for node_id, node in nodes.items():
        if node_id not in reachable:
            errors.append(f"{name}: node {node_id} unreachable")
        if "check" in node:
            if set(node.get("branches", {})) != OUTCOMES:
                errors.append(f"{name}: node {node_id} needs all three outcomes")
            for outcome, branch in node.get("branches", {}).items():
                if branch.get("next") not in nodes:
                    errors.append(f"{name}: node {node_id} {outcome} target missing")
        for branch in node.get("conditionalBranches", []):
            cond = branch.get("condition")
            if cond is not None and cond.get("kind") not in CONDITION_KINDS:
                errors.append(f"{name}: node {node_id} bad condition kind")
            if branch.get("next") not in nodes:
                errors.append(f"{name}: node {node_id} conditional target missing")
        if "check" not in node and "conditionalBranches" not in node:
            if not node.get("text"):
                errors.append(f"{name}: terminal {node_id} needs text")
    return errors

def validate_all(branch_dir=BRANCH_DIR):
    graphs = load_graphs(branch_dir)
    errors = []
    for name, graph in graphs.items():
        errors.extend(validate_graph(name, graph))
    return graphs, errors

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    from story_router import route
    graphs, errors = validate_all()
    report = {"graphs": len(graphs), "errors": errors, "routes": {}}
    for name, graph in graphs.items():
        result = route(graph["nodes"], graph["start"], seed=args.seed)
        report["routes"][name] = result["finalNode"]
    print(json.dumps(report, indent=2))
    raise SystemExit(1 if errors else 0)

if __name__ == "__main__":
    main()
