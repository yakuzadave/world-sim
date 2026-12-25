"""Build the Vantarum master state canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Master State.canvas"


def nid(n):
    return f"b1000000000000{n:02x}"


NODES = [
    ("## System, complete\n\n22 notes plus 4 workflow canvases.\nVault is source of truth.\nVoyage JSON is export only.", 0, 0),
    ("## Adopted defaults\n\nFact level hiddenInfo, event schema,\ntrack 7, ten segment clocks,\ndamage families, route graph.", 460, 0),
    ("## Attributes, 12\n\n10 authored ready.\nWounds and leadership promoted.\nContributors four, four, two, two.", 920, 0),
    ("## Resources, 6\n\n4 character, base 4, gain 1 per level.\nHeat and toxicity pressure clocks.\nAuthored recovery rates govern.", 0, 300),
    ("## Skills, 9\n\n2 combat, 7 utility.\nOne attribute each.\nDomain tags carry flavor.", 460, 300),
    ("## Abilities, 9\n\n6 ready, 3 draft bespoke.\nTwo requirements each.\nNormalization proposed.", 920, 300),
    ("## Triggers, 13\n\n6 ready, Quota Failure draft.\n6 threshold triggers at 3, 6, 10.\nScript compiles, never evals.", 0, 600),
    ("## Corpus audit\n\n49 objects, 0 errors.\n20 references resolved.\n2 faction gaps remain.", 460, 600),
    ("## Next\n\nWorld, factions, items, traits.\nThen Toll Trouble playtest slice.\nNumbers retune on evidence.", 920, 600),
]

EDGES = [
    (0, 1, "gap fill approved"),
    (2, 3, "contributors derive maxima"),
    (4, 5, "skills gate abilities"),
    (2, 4, "one attribute per skill"),
    (6, 3, "pressure moves clocks"),
    (7, 8, "audit gates next section"),
    (1, 6, "thresholds adopted"),
    (5, 3, "abilities spend and relieve"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-90, y=-90, width=1460, height=980, id=nid(0),
                  label="Vantarum master state, 2026-12-25")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(TextNode(x=x, y=y, width=400, height=220, id=nid(i), text=text))
    for j, (src, dst, label) in enumerate(EDGES, start=1):
        canvas.add_edge(
            Edge(fromNode=nid(src + 1), toNode=nid(dst + 1),
                 label=label, id=f"b2000000000000{j:02x}")
        )
    canvas.validate()
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and {len(canvas.edges)} edges")


if __name__ == "__main__":
    main()
