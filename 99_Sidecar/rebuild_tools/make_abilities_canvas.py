"""Build the Abilities Examples canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Abilities Examples.canvas"


def nid(n):
    return f"c1000000000000{n:02x}"


# name, status line, requirements, effect, x, y
ABILITIES = [
    ("Jury Rig", "ready, bonus 1, cooldown 1", "intellect + hazard_scan", "temporary tool", 0, 0),
    ("Read the Paint", "draft, bonus 1, cooldown 1", "initiative + hazard_scan", "suspected facts: exits, hazards, ownership", 420, 0),
    ("Brace for Impact", "ready, bonus 1, cooldown 2", "toughness + dodge", "reduce physical severity", 840, 0),
    ("Heat Dump", "ready, bonus 1, cooldown 2", "heat_sink + heat", "prevent or reduce heat clock", 0, 260),
    ("Iron Nerve", "ready, bonus 1, cooldown 2", "cool + morale", "prevent morale severity in public", 420, 260),
    ("Rumor Weave", "draft, bonus 1, cooldown 2", "savvy_trader + leadership", "false suspected fact, future complication", 840, 260),
    ("Mind Bulwark", "draft, bonus 1, cooldown 2", "willpower + focus", "reduce focus or morale severity, never immunity", 0, 520),
    ("Toxin Flush", "ready, bonus 1, cooldown 3", "chem_resilience + toxicity", "reduce toxicity clock", 420, 520),
    ("Black Clinic Hands", "ready, bonus 2, cooldown 3", "medicae + intellect", "stabilize another character", 840, 520),
]

EDGES = [
    (0, 1, "shared skill hazard_scan"),
    (3, 7, "pressure clock valves"),
    (4, 6, "nerve and focus defense"),
    (1, 5, "information play"),
    (7, 8, "body repair at a price"),
    (2, 8, "harm in, harm treated"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-80, y=-80, width=1340, height=860, id=nid(0),
                  label="Vantarum ability examples, nine received 2026-12-25")
    )
    for i, (name, status, req, effect, x, y) in enumerate(ABILITIES, start=1):
        text = f"## {name}\n\n{status}\nRequires: {req}\nEffect: {effect}"
        canvas.add_node(TextNode(x=x, y=y, width=360, height=200, id=nid(i), text=text))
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
