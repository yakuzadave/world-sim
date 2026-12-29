"""Quest chain save resume integration, queue item 112.

Item 101 chained whole quests in one call and item 104 kept one
quest position in a save slot. Neither could stop between quests,
or inside the second quest, and come back. The active position now
carries the whole chain plan, quest and graph ids plus seed per
step, and the index of the step in play. The plan rides in campaign
state and through save slots with the position, so a load knows
what remains without the caller restating the chain.

Resume never rerolls, at either scale. Inside a quest the saved
node and step stand, as item 104 proved. Across a boundary the
terminal advance clears the finished quest and opens the next plan
step in the same call, seed intact, so a save taken on the terminal
text, on the next start node, or mid graph in a later quest all
resume at the same place an uninterrupted chain would reach.
Event ids carry the chain position, so a repeated quest at a
repeated seed keeps distinct ids in every leg.

Graphs resolve by graph id from a caller supplied mapping. A plan
step whose graph is missing raises before any advance, so a partial
graph set can never strand the chain halfway through a boundary.
Terminal standing, debt, and fact effects stay the item 97
proposal. This driver invents none.
"""
import argparse
import copy
import json

from campaign_state import new_state
from quest_branches import load_graphs, validate_graph
from quest_state import (advance_quest, load_quest_slot, resume_quest,
                         save_quest_slot, start_quest,
                         validate_position)


def _plan(steps):
    """Chain plan entries from graph and seed steps, two or more."""
    plan = []
    graphs = {}
    for step in steps:
        if isinstance(step, dict):
            graph, seed = step.get("graph"), step.get("seed", 7)
        elif isinstance(step, (list, tuple)) and len(step) == 2:
            graph, seed = step
        else:
            raise ValueError(f"chain step shape unknown: {step!r}")
        if not isinstance(graph, dict) or "nodes" not in graph:
            raise ValueError("chain step graph must be a branch graph")
        if not isinstance(seed, int) or isinstance(seed, bool):
            raise ValueError("chain step seed must be an integer")
        plan.append({"questId": graph["questId"],
                     "graphId": graph["id"], "seed": seed})
        graphs[graph["id"]] = graph
    if len(plan) < 2:
        raise ValueError("a quest chain needs at least two quests")
    return plan, graphs


def _graph_for(graphs, graph_id):
    graph = graphs.get(graph_id)
    if graph is None:
        raise ValueError(f"no graph supplied for {graph_id}")
    return graph


def start_chain(state, steps):
    """Open the first quest of a chain, plan stored in the position."""
    plan, graphs = _plan(steps)
    first = plan[0]
    state = start_quest(state, graphs[first["graphId"]],
                        seed=first["seed"], chain_plan=plan,
                        chain_index=0)
    return state


def chain_status(state, graphs):
    """Resume summary for a saved chain position. No roll happens."""
    position = state.get("activeQuest")
    if not position:
        raise ValueError("no active quest chain to resume")
    if position.get("chainPlan") is None:
        raise ValueError("active quest carries no chain plan")
    errors = validate_position(
        position, _graph_for(graphs, position["graphId"]))
    if errors:
        raise ValueError("; ".join(errors))
    for entry in position["chainPlan"]:
        _graph_for(graphs, entry["graphId"])
    summary = resume_quest(state, graphs[position["graphId"]])
    summary["chainPlan"] = copy.deepcopy(position["chainPlan"])
    return summary


def advance_chain(state, graphs):
    """Advance one node, crossing into the next quest at a terminal.

    Returns the state and a record. When the node resolved is a
    terminal and the plan has a next step, that quest opens in the
    same call and the record names it under startedNext. When the
    plan is spent the record marks chainComplete and the active
    position is clear.
    """
    position = state.get("activeQuest")
    if not position or position.get("chainPlan") is None:
        raise ValueError("no active quest chain to advance")
    status = chain_status(state, graphs)
    plan, index = status["chainPlan"], status["chainIndex"]
    graph = graphs[position["graphId"]]
    state, record = advance_quest(state, graph)
    record["chainIndex"] = index
    record["startedNext"] = None
    record["chainComplete"] = False
    if record["via"] == "terminal":
        if index + 1 < len(plan):
            nxt = plan[index + 1]
            state = start_quest(state, graphs[nxt["graphId"]],
                                seed=nxt["seed"], chain_plan=plan,
                                chain_index=index + 1)
            record["startedNext"] = dict(nxt)
            record["activeQuest"] = copy.deepcopy(
                state.get("activeQuest"))
        else:
            record["chainComplete"] = True
    return state, record


def run_chain(state, graphs, max_steps=30):
    """Advance until the plan is spent. Records in order."""
    records = []
    for _ in range(max_steps):
        if not state.get("activeQuest"):
            return state, records
        state, record = advance_chain(state, graphs)
        records.append(record)
    raise ValueError("quest chain did not complete in max_steps")


def save_chain_slot(name, state, root=None):
    """Persist a chain position to a slot, plan included."""
    if not state.get("activeQuest") or \
            state["activeQuest"].get("chainPlan") is None:
        raise ValueError("no active quest chain to save")
    return save_quest_slot(name, state, root=root)


def load_chain_slot(name, graphs, root=None):
    """Load a slot and validate the chain position it carries."""
    state = load_quest_slot(name, root=root)
    chain_status(state, graphs)
    return state


def main():
    ap = argparse.ArgumentParser(description="Quest chain resume demo")
    ap.add_argument("--quests",
                    default="bribery_ledger,privilege_bypass")
    ap.add_argument("--seeds", default="1,1")
    ap.add_argument("--heat", type=int, default=1)
    args = ap.parse_args()
    names = [n.strip() for n in args.quests.split(",") if n.strip()]
    seeds = [int(s) for s in args.seeds.split(",") if s.strip()]
    if len(names) != len(seeds):
        print(json.dumps({"error": "one seed per quest required"}))
        return 1
    loaded = load_graphs()
    steps = []
    for name, seed in zip(names, seeds):
        if name not in loaded:
            print(json.dumps({"error": f"unknown graph: {name}"}))
            return 1
        errors = validate_graph(name, loaded[name])
        if errors:
            print(json.dumps({"graph": name, "errors": errors},
                             indent=2))
            return 1
        steps.append({"graph": loaded[name], "seed": seed})
    graphs = {step["graph"]["id"]: step["graph"] for step in steps}
    state = new_state()
    state["clocks"] = {"heat": args.heat, "toxicity": 0}
    try:
        state = start_chain(state, steps)
        state, first = advance_chain(state, graphs)
        from quest_state import campaign_to_slot, slot_to_campaign
        resumed = slot_to_campaign(campaign_to_slot(state))
        status = chain_status(resumed, graphs)
        resumed, records = run_chain(resumed, graphs)
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        return 1
    print(json.dumps({
        "firstStep": first, "resumed": status, "records": records,
        "finalClocks": resumed["clocks"],
        "activeQuestAfter": resumed["activeQuest"],
        "eventLog": resumed["eventLog"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
