"""Build the quest branch canvas with PyJSONCanvas.

Generated from corpus/06_Campaigns/QuestBranches JSON, one row per
graph: quest header, check node, setback node, three terminals.
Edges carry branch outcomes with clock effects and conditional
branches with their condition, else for the unconditional fallback.
Graphs validate through quest_branches first, and the finished
canvas must have zero orphan non group nodes.
"""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

from quest_branches import validate_all

OUT = Path(__file__).resolve().parent.parent / "Vantarum Quest Branches.canvas"

ROW_HEIGHT = 620
TERMINALS = ("clean_win", "costly_win", "escalation")


def nid(n):
    return f"a9800000000000{n:02x}"


def condition_label(condition):
    if condition is None:
        return "else"
    kind = condition.get("kind")
    if kind == "clock_at_least":
        return f"if {condition['clock']} at least {condition['value']}"
    if kind == "fact_discovered":
        return f"if {condition['factId']} discovered"
    if kind == "standing_at_least":
        return f"if {condition['factionId']} standing at least {condition['value']}"
    if kind == "resource_at_least":
        return f"if {condition['resource']} at least {condition['value']}"
    raise ValueError(f"unknown condition kind {kind}")


def branch_label(outcome, branch):
    label = outcome.replace("_", " ")
    clock = branch.get("clock")
    if clock:
        label += f", {clock['name']} plus {clock['add']}"
    return label


def orphan_nodes(canvas):
    degree = {}
    for edge in canvas.edges:
        degree[edge.fromNode] = degree.get(edge.fromNode, 0) + 1
        degree[edge.toNode] = degree.get(edge.toNode, 0) + 1
    return [
        node for node in canvas.nodes
        if not str(getattr(node, "type", "")).lower().endswith("group")
        and degree.get(node.id, 0) == 0
    ]


def build_canvas(graphs):
    canvas = Canvas(nodes=[], edges=[])
    names = sorted(graphs)
    canvas.add_node(
        GroupNode(
            x=-90, y=-90, width=2060, height=ROW_HEIGHT * len(names) + 60,
            id=nid(0),
            label=f"Vantarum quest branches, {len(names)} graphs, "
                  "terminals and conditional edges",
        )
    )
    node_seq = 0
    edge_seq = 0

    def add_node(text, x, y, width=420, height=200):
        nonlocal node_seq
        node_seq += 1
        node_id = nid(node_seq)
        canvas.add_node(
            TextNode(x=x, y=y, width=width, height=height, id=node_id, text=text)
        )
        return node_id

    def add_edge(src, dst, label):
        nonlocal edge_seq
        edge_seq += 1
        canvas.add_edge(
            Edge(fromNode=src, toNode=dst, label=label,
                 id=f"a9900000000000{edge_seq:02x}")
        )

    for row, name in enumerate(names):
        graph = graphs[name]
        y = row * ROW_HEIGHT
        nodes = graph["nodes"]
        start = nodes[graph["start"]]
        check = start["check"]
        header_id = add_node(
            f"## {name.replace('_', ' ').title()}\n\n"
            f"{graph['id']}\nStatus {graph['status']}, origin {graph['origin']}.\n"
            f"Start {graph['start']}.",
            0, y + 200,
        )
        check_id = add_node(
            f"## Check: {graph['start']}\n\n{check['label']}.\n"
            f"Modifier {check['modifier']}, difficulty {check['difficulty']}.\n"
            f"Setback: {graph.get('setbackNote', 'none recorded')}",
            480, y + 200,
        )
        setback = nodes["setback"]
        cond_lines = "\n".join(
            f"{condition_label(b.get('condition'))} to {b['next']}"
            for b in setback["conditionalBranches"]
        )
        setback_id = add_node(
            f"## Setback\n\nConditional branches, first match wins.\n{cond_lines}",
            960, y + 200,
        )
        terminal_ids = {}
        for i, terminal in enumerate(TERMINALS):
            terminal_ids[terminal] = add_node(
                f"## {terminal.replace('_', ' ').title()}\n\n"
                f"{nodes[terminal]['text']}",
                1440, y + i * 205,
            )
        add_edge(header_id, check_id, "start")
        for outcome in ("strong_success", "success", "failure"):
            branch = start["branches"][outcome]
            target = setback_id if branch["next"] == "setback" \
                else terminal_ids[branch["next"]]
            add_edge(check_id, target, branch_label(outcome, branch))
        for branch in setback["conditionalBranches"]:
            add_edge(setback_id, terminal_ids[branch["next"]],
                     condition_label(branch.get("condition")))
    canvas.validate()
    orphans = orphan_nodes(canvas)
    if orphans:
        raise ValueError(f"orphan canvas nodes: {[n.id for n in orphans]}")
    return canvas


def main():
    graphs, errors = validate_all()
    if errors:
        raise SystemExit("quest branch validation errors: " + "; ".join(errors))
    canvas = build_canvas(graphs)
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and "
          f"{len(canvas.edges)} edges, zero orphans")


if __name__ == "__main__":
    main()
