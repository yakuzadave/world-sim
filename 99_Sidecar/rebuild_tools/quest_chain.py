"""Multi quest session chain, queue item 101.

One quest through router_loop proves a branch graph commits. A
session is quests in sequence on one campaign state: the heat a
failed toll swap raised is still on the clock when the next quest
routes, and faction standing earned or owed before the session
still arms a standing conditional two quests later. This module
chains two or more branch graphs through router_loop on a single
state, in order, each quest routing from the state the previous
quest committed.

Carry is asserted, not assumed. Each step records clocks,
standing, and discovered fact count before and after. The next
step before values must equal the previous step after values,
the final event log must end with every chain event id in order
with no duplicates, and the caller state is never mutated. A
chain position suffix on every event id keeps a repeated quest
at a repeated seed from colliding with its first run in the log.

Standing and facts carry as state. Router scenes commit clock
deltas only today; terminal standing, debt, and fact effects
stay the item 97 proposal until Dave approves them, so this
chain invents none. What it proves is that standing and facts
already in state survive quest boundaries and still route the
conditional branches that read them.
"""
import argparse
import copy
import json

from campaign_state import new_state
from quest_branches import load_graphs, validate_graph
from router_loop import run_router_loop


def _step_parts(step):
    """One chain step as a graph and seed pair.

    Accepts a mapping with graph and optional seed, or a
    two item sequence of graph and seed. Anything else raises
    instead of being guessed at.
    """
    if isinstance(step, dict):
        graph = step.get("graph")
        seed = step.get("seed", 7)
    elif isinstance(step, (list, tuple)) and len(step) == 2:
        graph, seed = step
    else:
        raise ValueError(f"chain step shape unknown: {step!r}")
    if not isinstance(graph, dict) or "nodes" not in graph:
        raise ValueError("chain step graph must be a branch graph")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("chain step seed must be an integer")
    return graph, seed


def _snapshot(state):
    return {"clocks": dict(state.get("clocks", {})),
            "standing": dict(state.get("factionStanding", {})),
            "discoveredFactCount": len(
                state.get("discoveredFactIds", []))}


def run_quest_chain(steps, state=None, handlers=None,
                    location_id="location.red_ledger_countinghouse"):
    """Chain branch graphs on one campaign state, in order.

    Steps is a list of graph and seed pairs, at least two.
    Returns per quest summaries and the final committed state.
    Raises ValueError on a malformed chain and AssertionError
    when carry across a quest boundary does not hold.
    """
    parts = [_step_parts(step) for step in steps]
    if len(parts) < 2:
        raise ValueError("a quest chain needs at least two quests")
    current = copy.deepcopy(state) if state else new_state()
    starting_log = list(current.get("eventLog", []))
    summaries = []
    chain_event_ids = []
    for index, (graph, seed) in enumerate(parts):
        before = _snapshot(current)
        played = run_router_loop(
            graph, seed=seed, state=current, handlers=handlers,
            location_id=location_id,
            event_suffix=f"chain{index + 1}")
        current = played["result"]["state"]
        after = _snapshot(current)
        if summaries:
            previous = summaries[-1]["after"]
            assert before == previous, (before, previous)
        event_ids = [spec["eventOverride"]["id"]
                     for spec in played["scenes"]]
        chain_event_ids.extend(event_ids)
        summaries.append({
            "position": index + 1,
            "questId": played["questId"],
            "graphId": played["graphId"],
            "seed": seed,
            "finalNode": played["finalNode"],
            "scenes": len(played["scenes"]),
            "repairs": played["result"]["repairs"],
            "eventIds": event_ids,
            "before": before,
            "after": after})
    assert len(chain_event_ids) == len(set(chain_event_ids)), (
        "duplicate event id in chain")
    assert current["eventLog"] == starting_log + chain_event_ids
    assert current["lastEventId"] == chain_event_ids[-1]
    return {"quests": summaries,
            "scenesCommitted": sum(s["scenes"] for s in summaries),
            "repairs": sum(s["repairs"] for s in summaries),
            "eventIds": chain_event_ids,
            "state": current}


def _parse_standing(text):
    standing = {}
    for pair in filter(None, (text or "").split(",")):
        faction, sep, value = pair.partition("=")
        if not sep:
            raise ValueError(f"standing pair needs faction=value: {pair}")
        standing[faction.strip()] = int(value)
    return standing


def main():
    ap = argparse.ArgumentParser(description="Multi quest chain")
    ap.add_argument("--quests",
                    default="bribery_ledger,privilege_bypass")
    ap.add_argument("--seeds", default="1,1")
    ap.add_argument("--heat", type=int, default=1)
    ap.add_argument("--toxicity", type=int, default=0)
    ap.add_argument("--standing", default="")
    args = ap.parse_args()
    names = [name.strip() for name in args.quests.split(",")
             if name.strip()]
    seeds = [int(seed) for seed in args.seeds.split(",")
             if seed.strip()]
    if len(names) != len(seeds):
        print(json.dumps({"error": "one seed per quest required"}))
        return 1
    graphs = load_graphs()
    steps = []
    for name, seed in zip(names, seeds):
        if name not in graphs:
            print(json.dumps({"error": f"unknown graph: {name}"}))
            return 1
        errors = validate_graph(name, graphs[name])
        if errors:
            print(json.dumps({"graph": name, "errors": errors},
                             indent=2))
            return 1
        steps.append({"graph": graphs[name], "seed": seed})
    state = new_state()
    state["clocks"] = {"heat": args.heat, "toxicity": args.toxicity}
    try:
        state["factionStanding"] = _parse_standing(args.standing)
        chained = run_quest_chain(steps, state=state)
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        return 1
    print(json.dumps({
        "quests": chained["quests"],
        "scenesCommitted": chained["scenesCommitted"],
        "repairs": chained["repairs"],
        "finalClocks": chained["state"]["clocks"],
        "finalStanding": chained["state"]["factionStanding"],
        "eventLog": chained["state"]["eventLog"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
