"""Build the Factions conflict canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Factions Conflict Graph.canvas"


def nid(n):
    return f"f3000000000000{n:02x}"


NODES = [
    ("## Ledger Guild\n\nMajor, Countinghouse.\nDebt, enforceable truth.\nAuditor Rusk.", 0, 0),
    ("## Null Cartel\n\nMajor, Null Exchange.\nErasure, deniability.\nNo-Face Kel.", 460, 0),
    ("## Velvet Circuit\n\nMinor, Switchyard gap.\nAccess, secrets.\nSable Venn.", 920, 0),
    ("## Spire Regents\n\nMajor, Lift Terminus.\nAltitude, lineage.\nRegent Sol.", 920, 300),
    ("## Chrome Sepulcher\n\nMinor, Sepulcher Vault.\nAugmentation, devotion.\nPrior Chrome.", 460, 300),
    ("## Gravewater Kin\n\nMinor, Lock gap.\nKinship, useful dead.\nNessa Gravetide.", 0, 300),
    ("## Free Coil Union\n\nMajor, Union Boltroom.\nWorker survival, repair truth.\nCoil Mother Jan.", 0, 600),
    ("## Helix Furnace Combine\n\nMajor, Furnace Nine.\nOutput, discipline.\nMarta Helix.", 460, 600),
    ("## Bone Dust Reclaimers\n\nMinor draft, Sieve Yard gap.\nSalvage, proof by residue.\nToma Bone-Dust.", 920, 600),
    ("## Chain Choir\n\nMinor, Choir House gap.\nMutual aid, work songs.\nCantor Pask.", 460, 900),
]

EDGES = [
    (0, 1, "records against erasure"),
    (1, 2, "absence against access"),
    (2, 3, "private lift against lineage"),
    (4, 5, "implants against the useful dead"),
    (6, 7, "proof against output"),
    (0, 6, "debt against survival"),
    (8, 7, "one way, ash rights"),
    (9, 7, "one way, hymns against discipline"),
    (4, 3, "one way, standing wanted"),
    (3, 6, "one way, threat from below"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-90, y=-90, width=1460, height=1300, id=nid(0),
                  label="Vantarum factions, ten received, Municipal Enclosure and Helix Ascendants missing")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(TextNode(x=x, y=y, width=400, height=220, id=nid(i), text=text))
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"f4000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
