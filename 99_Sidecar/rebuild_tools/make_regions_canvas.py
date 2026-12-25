"""Build the Regions map canvas with PyJSONCanvas, placed by authored x and y."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Regions Map.canvas"


def nid(n):
    return f"c1000000000000{n:02x}"


# name, x, y, note. Canvas position scales authored coordinates, y inverted.
REGIONS = [
    ("Sintered Barrens", -4, -1, "Ready, known false.\nAsh plain beyond patrol.\nBone Dust, Helix Combine."),
    ("Gravewater Sump", -2, -2, "Ready, known.\nBlack canals, bone docks.\nGravewater Kin, Null Cartel."),
    ("Furnace Belt", -1, 0, "Ready, known.\nFurnaces and barracks.\nCombine, Free Coil, Bone Dust."),
    ("Redmarket", 1, -1, "Ready, known.\nTwo prices, witnesses for sale.\nLedger, Enclosure, Null Cartel."),
    ("Spireline", 0, 2, "Ready, known.\nElevation is law.\nRegents, Velvet Circuit, Sepulcher."),
    ("Echo Helix Spire", 2, 3, "Draft, bespoke only.\nFailed succession experiment.\nAscendants, Sepulcher, Velvet."),
]

EDGES = [
    (2, 3, "toll road, distance 3"),
    (2, 1, "sluice stairs, distance 3"),
    (2, 4, "worker lifts, distance 3"),
    (3, 4, "market to law, distance 4"),
    (1, 0, "ash shore, distance 3"),
    (2, 0, "salvage road, distance 4"),
    (4, 5, "service corridors, distance 3"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-1520, y=-1120, width=2480, height=1960, id=nid(0),
                  label="Vantarum regions by authored coordinates, y as elevation")
    )
    for i, (name, x, y, note) in enumerate(REGIONS, start=1):
        canvas.add_node(
            TextNode(x=x * 340, y=-y * 340, width=320, height=190, id=nid(i),
                     text=f"## {name}\n\nCoordinates {x}, {y}.\n{note}")
        )
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"c2000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
