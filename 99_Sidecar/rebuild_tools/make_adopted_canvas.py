"""Build the Adopted System Defaults canvas with PyJSONCanvas."""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

OUT = Path(__file__).resolve().parent.parent / "Vantarum Adopted System Defaults.canvas"

# Deterministic 16 character hex IDs, readable in diffs.
def nid(n):
    return f"b1000000000000{n:02x}"


NODES = [
    ("# Adopted System Defaults\n\nApproved by Dave, 2026-12-25.\nVault stores truth. Campaign state stores what happened.\nPython owns arithmetic and legality. Agents own framing and voice.", 0, 0),
    ("## Hidden facts\n\nFact level hiddenInfo: stable ID, audience, reveal conditions, reveal text.\nCampaign state stores discovered and suspected fact IDs.\nRenderer sees visible facts only.", 420, 0),
    ("## Events\n\nTyped deltas, narration constraints, validator reason codes.\nOne repair attempt, then the proposal drops.\nDirector reframes without it.", 840, 0),
    ("## Resources\n\nMaximum = 4 + average of contributing attributes, rounded down.\nStarting track 7. Severity 1 cost, 2 hard, 3 severe.\nNPC wounds = health / 12, rounded up. Minimum 6.", 0, 260),
    ("## Pressure clocks\n\nHeat and toxicity: visible, ten segments, referee owned.\n3 complication, 6 faction or impairment move, 10 crisis.\nCrisis fires, clock resets to 6.", 420, 260),
    ("## Damage and routes\n\nFamilies: physical, energy and force, chemical and biological, exotic.\nExplosive names a payload family.\nRoutes name owner, toll, hazards. Distance is pressure.", 840, 260),
    ("## Quest gate\n\nFive ingredients as required fields.\nStory starts: place, pressure, visible NPC, witnesses, noncombat route.\nAuthored exceptions state an override reason.", 0, 520),
    ("## Small systems\n\nTips guide the narrator, surface to the player by pressure.\nName filter extends to surnames, factions, places.\nSkills and abilities keep Voyage values, bespoke runtime rules govern play.", 420, 520),
    ("## Next proof\n\nToll Trouble playtest slice.\nOne hidden fact, validator scored quest, visible heat clock,\none rejected and repaired proposal, rest scene recovery.", 840, 520),
]

EDGES = [
    (0, 1, "secrets"),
    (0, 2, "state changes"),
    (1, 2, "discovery events"),
    (2, 3, "resource deltas"),
    (2, 4, "clock deltas"),
    (3, 5, "severity"),
    (4, 5, "exposure"),
    (0, 6, "generation gate"),
    (6, 8, "playtest quest"),
    (4, 8, "heat clock live"),
    (1, 8, "sealed package fact"),
    (7, 8, "narrator guidance"),
]


def main():
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(x=-80, y=-80, width=1340, height=860, id=nid(0),
                  label="Vantarum adopted system defaults")
    )
    for i, (text, x, y) in enumerate(NODES, start=1):
        canvas.add_node(
            TextNode(x=x, y=y, width=360, height=200, id=nid(i), text=text)
        )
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
