"""Build the Triggers Examples canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Triggers Examples.canvas"


def nid(n):
    return f"a1000000000000{n:02x}"


NODES = [
    ("## Heat Spike\n\nReady, recurring.\nPublic violence, alarm, checkpoint.\nHeat plus 1, Enclosure attention.", 0, 0),
    ("## Quota Failure\n\nDraft, bespoke only, recurring.\nFurnace quota missed.\nHeat plus 2, wage claim choice.", 420, 0),
    ("## Debt Marker Due\n\nReady, fires once.\nSession start, failed bargain.\nLedger Guild calls the debt.", 840, 0),
    ("## Toxic Spill\n\nReady, recurring.\nContainer breached, sump ruptured.\nToxicity plus 1, skill check.", 0, 260),
    ("## Bad Air Bloom\n\nReady, recurring.\nSealed space, broken vent.\nToxicity plus 1, Chem Resilience.", 420, 260),
    ("## Rumor Spread\n\nReady, recurring.\nPublic scene witnessed.\nRumor moves to a new faction.", 840, 260),
    ("## Augment Glitch\n\nReady, fires once.\nImplant stressed, firmware wakes.\nFocus complication, Sepulcher.", 420, 520),
]

EDGES = [
    (0, 1, "both raise heat"),
    (1, 2, "debt made enforceable"),
    (3, 4, "both raise toxicity"),
    (0, 5, "witnesses feed rumor"),
    (6, 3, "leaking implant route"),
    (5, 2, "reputation becomes leverage"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-80, y=-80, width=1340, height=860, id=nid(0),
                  label="Vantarum trigger examples, seven received 2026-12-25")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(TextNode(x=x, y=y, width=360, height=200, id=nid(i), text=text))
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"a2000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
