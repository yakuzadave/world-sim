"""Build the Locations map canvas with PyJSONCanvas, placed by authored x and y."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Locations Map.canvas"


def nid(n):
    return f"d1000000000000{n:02x}"


LOCATIONS = [
    ("Bone Filter Fields", -4, -2, "Barrens, ready unknown.\nEvidence in the filters."),
    ("Shardwind Gate", -3, -1, "Barrens, ready unknown.\nToll in filters, water, names."),
    ("Union Boltroom", -2, 0, "Furnace Belt, ready.\nPressure map proves negligence."),
    ("Furnace Nine", -1, 0, "Furnace Belt, ready.\nBleed valves stripped."),
    ("Red Ledger Countinghouse", 1, -1, "Redmarket, ready.\nDebt with ritual care."),
    ("Null Exchange", 2, -2, "Redmarket, ready.\nErased records duplicated."),
    ("Sepulcher Vault", 1, 2, "Spireline, ready.\nImplants hold confessions."),
    ("Regent Lift Terminus", 0, 3, "Spireline, ready.\nSeal, bloodline, breath."),
    ("Helix Research Platform", 2, 4, "Echo Helix, draft.\nSuccession archive."),
    ("Falling Spiral Hab", 3, 3, "Echo Helix, draft.\nSupports hollowed out."),
]

EDGES = [
    (0, 1, "ash road"),
    (1, 2, "checkpoint to bolt store"),
    (2, 3, "proof against furnace"),
    (3, 4, "heat contracts to debt"),
    (4, 5, "ledger against erasure"),
    (4, 6, "debt climbs"),
    (6, 7, "clinic to terminus"),
    (7, 8, "privilege to experiment"),
    (8, 9, "archive above hab"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-1520, y=-1620, width=2820, height=2620, id=nid(0),
                  label="Vantarum locations by authored coordinates, Gravewater Sump empty")
    )
    for i, (name, x, y, note) in enumerate(LOCATIONS, start=1):
        canvas.add_node(
            TextNode(x=x * 340, y=-y * 340, width=320, height=170, id=nid(i),
                     text=f"## {name}\n\nCoordinates {x}, {y}.\n{note}")
        )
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
