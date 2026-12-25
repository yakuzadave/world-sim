"""Build the Resources canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Resources.canvas"


def nid(n):
    return f"e1000000000000{n:02x}"


NODES = [
    ("## Wounds\n\nCharacter resource, isHealth.\nBase 4, gain 1 per level.\nRecharge 0. Treatment only.", 0, 0),
    ("## Stamina\n\nCharacter resource.\nBase 4, gain 1 per level.\nRecharge 1, rest x3.", 420, 0),
    ("## Morale\n\nCharacter resource.\nBase 4, gain 1 per level.\nRecharge 1, rest x2.", 840, 0),
    ("## Focus\n\nCharacter resource.\nBase 4, gain 1 per level.\nRecharge 1, rest x2.", 0, 260),
    ("## Heat\n\nPressure clock, starts 0, max 10.\nNo passive recharge.\nAttention, warrants, scrutiny.", 420, 260),
    ("## Toxicity\n\nPressure clock, starts 0, max 10.\nNo passive recharge.\nPoison, chemicals, sump.", 840, 260),
    ("## Reconciliation adopted\n\nBase 4 plus average contributors = track 7 at start.\nClock thresholds 3, 6, 10, reset to 6.\nAuthored recovery rates govern.\nApproved by Dave, 2026-12-25.", 420, 520),
]

EDGES = [
    (6, 0, "derives"),
    (6, 1, "derives"),
    (6, 2, "derives"),
    (6, 3, "derives"),
    (6, 4, "rescales thresholds"),
    (6, 5, "rescales thresholds"),
    (4, 2, "scrutiny pressures nerve"),
    (5, 0, "toxin injury converts by referee ruling"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-80, y=-80, width=1340, height=860, id=nid(0),
                  label="Vantarum resources, six examples received 2026-12-25")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(TextNode(x=x, y=y, width=360, height=200, id=nid(i), text=text))
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"e2000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
