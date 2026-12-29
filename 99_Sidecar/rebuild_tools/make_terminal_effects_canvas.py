"""Build the terminal effects canvas with PyJSONCanvas, item 102.

Generated from the item 97 proposal data in terminal_effects.py,
one row per branch graph: quest header, three terminals, and one
node per proposed effect with the effect kind on its edge. The
proposal stays labeled on every header. Nothing here lands in
campaign state or in a graph file until Dave approves the shape
and the values, so the canvas is a review surface, not canon.
The proposal validates through terminal_effects first, and the
finished canvas must have zero orphan non group nodes.
"""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

from make_quest_branches_canvas import TERMINALS, orphan_nodes
from quest_branches import validate_all
from terminal_effects import PROPOSED, describe, validate_proposal

OUT = (Path(__file__).resolve().parent.parent
       / "Vantarum Terminal Effects.canvas")

ROW_HEIGHT = 620


def nid(n):
    return f"c102000000000{n:03x}"


def build_canvas(graphs, proposed=None):
    proposed = PROPOSED if proposed is None else proposed
    canvas = Canvas(nodes=[], edges=[])
    names = sorted(graphs)
    terminals = sum(len(proposed[name]) for name in names)
    effects = sum(len(proposed[name][node])
                  for name in names for node in proposed[name])
    canvas.add_node(
        GroupNode(
            x=-90, y=-90, width=1620,
            height=ROW_HEIGHT * len(names) + 60,
            id=nid(0),
            label=f"Vantarum terminal effects proposal, "
                  f"{terminals} terminals, {effects} proposed "
                  f"effects, draft bespoke only, awaiting Dave "
                  f"approval",
        )
    )
    node_seq = 0
    edge_seq = 0

    def add_node(text, x, y, width=420, height=200):
        nonlocal node_seq
        node_seq += 1
        node_id = nid(node_seq)
        canvas.add_node(
            TextNode(x=x, y=y, width=width, height=height,
                     id=node_id, text=text)
        )
        return node_id

    def add_edge(src, dst, label):
        nonlocal edge_seq
        edge_seq += 1
        canvas.add_edge(
            Edge(fromNode=src, toNode=dst, label=label,
                 id=f"d102000000000{edge_seq:03x}")
        )

    for row, name in enumerate(names):
        graph = graphs[name]
        y = row * ROW_HEIGHT
        header_id = add_node(
            f"## {name.replace('_', ' ').title()}\n\n"
            f"{graph['id']}\n"
            f"Graph status {graph['status']}, origin "
            f"{graph['origin']}.\n"
            f"Proposal, draft, bespoke only, origin "
            f"claude_draft. Effects land nowhere until Dave "
            f"approves item 97.",
            0, y + 200,
        )
        for i, terminal in enumerate(TERMINALS):
            terminal_id = add_node(
                f"## {terminal.replace('_', ' ').title()}\n\n"
                f"{graph['nodes'][terminal]['text']}",
                480, y + i * 205,
            )
            add_edge(header_id, terminal_id,
                     terminal.replace("_", " "))
            for j, effect in enumerate(proposed[name][terminal]):
                effect_id = add_node(
                    describe(effect) + ".",
                    960, y + i * 205 + j * 68,
                    width=520, height=60,
                )
                add_edge(terminal_id, effect_id, effect["kind"])
    canvas.validate()
    orphans = orphan_nodes(canvas)
    if orphans:
        raise ValueError(f"orphan canvas nodes: {[n.id for n in orphans]}")
    return canvas


def main():
    graphs, errors = validate_all()
    if errors:
        raise SystemExit("quest branch validation errors: "
                         + "; ".join(errors))
    errors = validate_proposal(graphs=graphs)
    if errors:
        raise SystemExit("terminal effects proposal errors: "
                         + "; ".join(errors))
    canvas = build_canvas(graphs)
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and "
          f"{len(canvas.edges)} edges, zero orphans, "
          f"proposal labeled draft")


if __name__ == "__main__":
    main()
