"""Build the wired world canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Wired World.canvas"


def nid(n):
    return f"e3000000000000{n:02x}"


NODES = [
    ("## Vantarum Hive\n\nRealm, ready.\nClean air, heat, law, debt, space\nsold as privileges.", 460, -340),
    ("## Sintered Barrens\n\nBone Filter Fields, Shardwind Gate.\nPurge evidence chain.", -920, 0),
    ("## Gravewater Sump\n\nMournlight Ferry, Sluice Shrine.\nDraft gap fills, managed water.", -460, 340),
    ("## Furnace Belt\n\nFurnace Nine, Union Boltroom.\nNegligence chain, three facts.", -460, 0),
    ("## Redmarket\n\nCountinghouse, Null Exchange.\nErased records chain.", 460, 340),
    ("## Spireline\n\nSepulcher Vault, Lift Terminus.\nPrivilege bypass chain.", 460, 0),
    ("## Echo Helix Spire\n\nResearch Platform, Falling Hab.\nDraft region, succession chain.", 920, -340),
    ("## Routes, 12 draft\n\nOwner, toll, hazard, clock.\nTolls in filters, names, favors,\npermits, confessions.", 0, 680),
    ("## Factions, 11 gaps\n\nEvery wire ends at a faction.\nNext section the graph wants.", 920, 340),
]

EDGES = [
    (0, 1, "region"),
    (0, 2, "region"),
    (0, 3, "region"),
    (0, 4, "region"),
    (0, 5, "region"),
    (0, 6, "region"),
    (7, 3, "heat routes"),
    (7, 2, "toxicity routes"),
    (8, 4, "ledger and cartel"),
    (8, 5, "regents and sepulcher"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-1080, y=-560, width=2520, height=1620, id=nid(0),
                  label="Vantarum wired world, 2026-12-25")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(TextNode(x=x, y=y, width=400, height=220, id=nid(i), text=text))
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"e4000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
