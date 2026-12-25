"""Build the Skills Examples canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Skills Examples.canvas"


def nid(n):
    return f"f1000000000000{n:02x}"


NODES = [
    ("## Overwatch\n\nCombat, ballistic_skill.\nHold a firing line, cover an ally.", 0, 0),
    ("## Dodge\n\nCombat, initiative.\nMove before harm lands.\nFeeds Brace for Impact.", 420, 0),
    ("## Clamber\n\nUtility agility, movement.\nLadders, ducts, gantries.", 840, 0),
    ("## Heat Sink\n\nUtility hazard, toughness.\nFeeds Heat Dump.", 0, 260),
    ("## Chem Resilience\n\nUtility hazard, toughness.\nFeeds Toxin Flush.", 420, 260),
    ("## Lie Low\n\nUtility stealth, cool.\nHeat relief procedure.", 840, 260),
    ("## Savvy Trader\n\nUtility social, leadership.\nFeeds Rumor Weave.", 0, 520),
    ("## Medicae\n\nUtility medical, intellect.\nFeeds Black Clinic Hands.", 420, 520),
    ("## Hazard Scan\n\nUtility technical, intellect.\nFeeds Jury Rig and Read the Paint.", 840, 520),
]

EDGES = [
    (0, 1, "combat pair"),
    (3, 4, "hazard pair, toughness"),
    (3, 5, "heat made, heat shed"),
    (7, 4, "bad chems identified and endured"),
    (8, 3, "hazard read before hazard endured"),
    (6, 5, "crowd as cover and market"),
    (2, 5, "route out, then disappear"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-80, y=-80, width=1340, height=860, id=nid(0),
                  label="Vantarum skill examples, nine received 2026-12-25")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(TextNode(x=x, y=y, width=360, height=200, id=nid(i), text=text))
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"f2000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
