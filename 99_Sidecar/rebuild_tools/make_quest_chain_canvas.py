"""Build the quest chain canvas with PyJSONCanvas, items 117 and 127.

Generated from the branch graph files and the item 97 proposal
data: chain plan steps for every graph that can sit in a plan,
the worked default chain, terminal advance across a quest
boundary, the three save resume points, carry across boundaries,
and the terminal effects preview track. The preview stays
labeled proposal, draft, bespoke only, origin claude_draft,
because its effects land nowhere until Dave approves item 97.
Item 127 syncs the canvas labels with the save slot summary
shape from item 118: chainLength and chainRemaining derive
through save_slot_ui.chain_summary, never hand counted here,
and the no chain empty shape is named beside the worked chain.
Graphs and the proposal validate first, and the finished canvas
must have zero orphan non group nodes.
"""

from pathlib import Path

from pyjsoncanvas import Canvas, Edge, GroupNode, TextNode

from make_quest_branches_canvas import TERMINALS, orphan_nodes
from quest_branches import validate_all
from save_slot_ui import chain_summary
from terminal_effects import PROPOSED, validate_proposal

OUT = (Path(__file__).resolve().parent.parent
       / "Vantarum Quest Chain.canvas")

ROW_HEIGHT = 220
DEFAULT_CHAIN = ("bribery_ledger", "privilege_bypass")


def nid(n):
    return f"c117000000000{n:03x}"


def default_chain_summary(graphs):
    """Save slot summary shape for the worked default chain.

    Builds the opening activeQuest position for step one and runs
    it through chain_summary, so canvas labels carry the same
    chainLength and chainRemaining a save slot summary would.
    Remaining lists quest ids after the current step only.
    """
    plan = [{"questId": graphs[name]["questId"],
             "graphId": graphs[name]["id"], "seed": 1}
            for name in DEFAULT_CHAIN]
    first = graphs[DEFAULT_CHAIN[0]]
    position = {"questId": first["questId"],
                "graphId": first["id"],
                "nodeId": first["start"], "seed": 1,
                "step": 0, "path": [],
                "chainPlan": plan, "chainIndex": 0}
    return chain_summary(position)


def summary_label(summary):
    remaining = ", ".join(summary["chainRemaining"]) or "none"
    return (f"chainLength {summary['chainLength']}, "
            f"chainIndex {summary['chainIndex']}, "
            f"chainRemaining {remaining}")


def build_canvas(graphs, proposed=None):
    proposed = PROPOSED if proposed is None else proposed
    for name in DEFAULT_CHAIN:
        if name not in graphs:
            raise ValueError(
                f"default chain graph missing: {name}")
    for name in sorted(graphs):
        if name not in proposed:
            raise ValueError(
                f"no proposed terminal effects for graph: {name}")
    names = sorted(graphs)
    ready = sum(1 for name in names
                if graphs[name]["status"] == "ready")
    draft = len(names) - ready
    terminals = sum(len(proposed[name]) for name in names)
    effects = sum(len(proposed[name][node])
                  for name in names for node in proposed[name])
    worked = default_chain_summary(graphs)
    empty = chain_summary(None)
    worked_label = summary_label(worked)

    plan_details = [
        ("Plan entry shape",
         "Each chain plan step carries questId, graphId, and "
         "seed. The plan rides in activeQuest as chainPlan with "
         "chainIndex naming the step in play, so a load knows "
         "what remains without the caller restating the chain. "
         "A chain needs at least two quests. Save slot "
         "summaries derive chainLength from the plan and "
         "chainRemaining as the quest ids after chainIndex, "
         "so the current quest is never counted as remaining."),
        ("Worked default chain",
         "Step 1 bribery_ledger seed 1, then step 2 "
         "privilege_bypass seed 1, the default chain in "
         "quest_chain and quest_chain_state. A repeated quest "
         "at a repeated seed keeps distinct event ids through "
         "the chain position suffix. Save slot summary shape "
         f"at the opening position: {worked_label}. " 
         f"No chain reads chainLength {empty['chainLength']} "
         "with chainRemaining empty, one shape for old slots "
         "and single quests."),
    ]
    graph_cards = []
    for name in names:
        graph = graphs[name]
        if graph["status"] == "draft":
            standing = ("Draft graph, bespoke only, awaiting "
                        "Dave promotion.")
        else:
            standing = "Ready graph."
        graph_cards.append(
            (name.replace("_", " ").title(),
             f"{graph['id']}\n{graph['questId']}\n"
             f"Graph status {graph['status']}, origin "
             f"{graph['origin']}. {standing}\n"
             f"Terminals: {', '.join(TERMINALS)}."))

    sections = [
        ("Chain plan steps",
         f"{len(names)} branch graphs can sit in a chain plan, "
         f"{ready} ready and {draft} draft. Draft graphs stay "
         f"draft until Dave promotes them.",
         plan_details + graph_cards),
        ("Terminal advance",
         "Crossing a quest boundary is one call, not a restart.",
         [("Terminal opens the next quest",
           "When the node resolved is a terminal and the plan "
           "has a next step, the finished quest clears and the "
           "next plan step opens in the same call, seed intact. "
           "The record names it under startedNext."),
          ("Plan spent",
           "When the plan is spent the record marks "
           "chainComplete and the active position is clear. No "
           "quest is left half open at the end of a chain."),
          ("Missing graph stops early",
           "Graphs resolve by graph id from a caller supplied "
           "mapping. A plan step whose graph is missing raises "
           "before any advance, so a partial graph set can "
           "never strand the chain halfway through a "
           "boundary.")]),
        ("Save resume points",
         "The chain plan and index persist in save slots with "
         f"the active position. Worked chain summary: "
         f"{worked_label}.",
         [("Save on the terminal text",
           "A save taken on the terminal text resumes at the "
           "same place an uninterrupted chain would reach, "
           "with the next plan step still ahead."),
          ("Save on the next start node",
           "A save taken on the next quest start node resumes "
           "there, chainIndex already advanced, seed intact."),
          ("Save mid graph in a later quest",
           "A save taken mid graph in a later quest resumes "
           "at the saved node and step. Resume never rerolls, "
           "at either scale."),
          ("Load validates the position",
           "Loading a chain slot validates the chain position "
           "it carries against its graph before play resumes. "
           "A slot with no chain plan is refused as a chain "
           "slot.")]),
        ("Carry across boundaries",
         "One campaign state runs the whole chain, in order.",
         [("Clocks, standing, and facts carry",
           "Heat raised in one quest is still on the clock "
           "when the next quest routes. Faction standing and "
           "discovered facts already in state survive quest "
           "boundaries and still arm the conditional branches "
           "that read them."),
          ("Carry is asserted",
           "Each step records clocks, standing, and discovered "
           "fact count before and after. The next step before "
           "values must equal the previous step after values, "
           "and the caller state is never mutated."),
          ("Event log stays ordered",
           "The final event log ends with every chain event id "
           "in order, with no duplicates, and lastEventId "
           "names the final chain event.")]),
        ("Terminal effects preview, proposal",
         f"Proposal, draft, bespoke only, origin claude_draft. "
         f"{terminals} terminals and {effects} proposed "
         f"effects from item 97, awaiting Dave approval.",
         [("Preview copy only",
           "With the terminal effects proposal flag on, a "
           "preview track routes each quest from a copied "
           "state and applies the proposed effects to that "
           "copy through the runtime validator. Landed stays "
           "false. Effects land nowhere until Dave approves "
           "item 97. Committed summaries, event ids, and "
           "final state are identical with the flag on or off."),
          ("Divergence and invalid relief",
           "Preview standing can arm a later conditional "
           "where the committed track stays put, and that "
           "divergence is flagged per quest. A preview "
           "terminal the validator rejects, clock relief at "
           "zero today, is reported with its errors and the "
           "preview track continues from the unchanged copy, "
           "which keeps the open floor rule visible.")]),
    ]

    total_rows = sum(len(details) for _, _, details in sections)
    canvas = Canvas(nodes=[], edges=[])
    canvas.add_node(
        GroupNode(
            x=-90, y=-90, width=1740,
            height=ROW_HEIGHT * total_rows + 60,
            id=nid(0),
            label=f"Vantarum quest chain, {len(names)} graphs, "
                  f"chain plan steps, {worked_label}, terminal "
                  f"advance, save resume points, proposal "
                  f"preview labeled draft",
        )
    )
    node_seq = 0
    edge_seq = 0

    def add_node(text, x, y, width=420, height=200):
        nonlocal node_seq
        node_seq += 1
        node_id = nid(node_seq)
        canvas.add_node(
            TextNode(x=x, y=y, width=width, height=height,
                     id=node_id, text=text)
        )
        return node_id

    def add_edge(src, dst, label):
        nonlocal edge_seq
        edge_seq += 1
        canvas.add_edge(
            Edge(fromNode=src, toNode=dst, label=label,
                 id=f"d117000000000{edge_seq:03x}")
        )

    hub_id = add_node(
        "## Quest chain\n\n"
        "Quests in sequence on one campaign state, each "
        "routing from the state the previous quest committed. "
        "Chain plan, terminal advance, and save resume come "
        "from quest_chain and quest_chain_state. The terminal "
        "effects preview is a proposal until Dave approves "
        f"item 97. Worked chain save slot summary: "
        f"{worked_label}.",
        0, ROW_HEIGHT * (total_rows // 2),
    )
    card_ids = {}
    detail_ids = {}
    row = 0
    for title, summary, details in sections:
        header_id = add_node(
            f"## {title}\n\n{summary}", 520, row * ROW_HEIGHT)
        add_edge(hub_id, header_id, title.lower())
        for detail_title, body in details:
            detail_id = add_node(
                f"## {detail_title}\n\n{body}",
                1040, row * ROW_HEIGHT, width=520)
            detail_ids[detail_title] = detail_id
            if detail_title in (
                    name.replace("_", " ").title()
                    for name in names):
                label = "plan step"
            else:
                label = detail_title.lower()
            add_edge(header_id, detail_id, label)
            row += 1
        for name in names:
            card_title = name.replace("_", " ").title()
            if card_title in detail_ids:
                card_ids[name] = detail_ids[card_title]
    worked_id = detail_ids["Worked default chain"]
    for position, name in enumerate(DEFAULT_CHAIN):
        add_edge(worked_id, card_ids[name],
                 f"step {position + 1} of "
                 f"{worked['chainLength']}, remaining "
                 f"{worked['chainLength'] - position - 1}")
    add_edge(detail_ids["Terminal opens the next quest"],
             detail_ids["Save on the next start node"],
             "save here")
    canvas.validate()
    orphans = orphan_nodes(canvas)
    if orphans:
        raise ValueError(f"orphan canvas nodes: {[n.id for n in orphans]}")
    return canvas


def main():
    graphs, errors = validate_all()
    if errors:
        raise SystemExit("quest branch validation errors: "
                         + "; ".join(errors))
    errors = validate_proposal(graphs=graphs)
    if errors:
        raise SystemExit("terminal effects proposal errors: "
                         + "; ".join(errors))
    canvas = build_canvas(graphs)
    OUT.write_text(canvas.to_json(), encoding="utf-8")
    print(f"Wrote {OUT} with {len(canvas.nodes)} nodes and "
          f"{len(canvas.edges)} edges, zero orphans, "
          f"proposal labeled draft")


if __name__ == "__main__":
    main()
