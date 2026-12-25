"""Build the Attributes to Resources canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Attributes to Resources.canvas"


def nid(n):
    return f"d1000000000000{n:02x}"


# label, x, y
NODES = [
    ("## Stamina\n\nPhysical exertion and combat tempo.\nTrack 7 at starting attributes.", 420, 0),
    ("Movement (Mv)\nWeapon Skill (WS)\nStrength (S)\nAttacks (A)", 0, 0),
    ("## Focus\n\nAim, reaction, mental discipline.\nTrack 7 at starting attributes.", 420, 260),
    ("Ballistic Skill (BS)\nInitiative (I)\nWillpower (WP)\nIntellect (Int)", 0, 260),
    ("## Wounds\n\nDurability.\nTrack 7 at starting attributes.", 420, 520),
    ("Toughness (T)\nWounds (not yet received)", 0, 520),
    ("## Morale\n\nNerve and command.\nTrack 7 at starting attributes.", 420, 780),
    ("Cool (Cl)\nLeadership (not yet received)", 0, 780),
    ("## Adopted formula\n\nMaximum = 4 + average of contributing attributes, rounded down.\nPreserves approved track of 7.\nApproved by Dave, 2026-12-25.", 840, 260),
]

EDGES = [
    (1, 0, "modifies, amount 1 each"),
    (3, 2, "modifies, amount 1 each"),
    (5, 4, "modifies, amount 1 each"),
    (7, 6, "modifies, amount 1 each"),
    (8, 0, "derives"),
    (8, 2, "derives"),
    (8, 4, "derives"),
    (8, 6, "derives"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-80, y=-80, width=1340, height=1120, id=nid(0),
                  label="Vantarum attributes to resources, ten examples received 2026-12-25")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(TextNode(x=x, y=y, width=360, height=200, id=nid(i), text=text))
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"d2000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
