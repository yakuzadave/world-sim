"""Story routing based on dice outcomes and conditional branches.

Branch graph: nodes with check, difficulty, modifier, branches keyed
strong_success, success, failure, plus condition branches heat,
toxicity, standing, fact discovered, resource. Router rolls through
vantarum_dice, evaluates conditions against campaign state, returns
path, events, next node. Deterministic seed mode.
"""
import argparse, json
from vantarum_dice import check, clock_advance

def condition_met(cond, state):
    if not cond:
        return True
    kind = cond.get("kind")
    if kind == "clock_at_least":
        return state.get("clocks", {}).get(cond["clock"], 0) >= cond["value"]
    if kind == "fact_discovered":
        return cond["factId"] in state.get("discoveredIds", [])
    if kind == "standing_at_least":
        return state.get("standing", {}).get(cond["factionId"], 0) >= cond["value"]
    if kind == "resource_at_least":
        return state.get("resources", {}).get(cond["resource"], 0) >= cond["value"]
    return False

def route(graph, start, state=None, seed=7, max_steps=10):
    state = state or {"clocks": {"heat": 2, "toxicity": 0}, "discoveredIds": [],
                      "standing": {}, "resources": {}}
    node_id = start; path = []; events = []
    for step in range(max_steps):
        node = graph[node_id]
        conditional = None
        for branch in node.get("conditionalBranches", []):
            if condition_met(branch.get("condition"), state):
                conditional = branch; break
        if conditional:
            path.append({"node": node_id, "via": "conditional",
                         "condition": conditional.get("condition"),
                         "next": conditional["next"]})
            node_id = conditional["next"]
            if node_id not in graph: break
            continue
        if "check" not in node:
            path.append({"node": node_id, "via": "terminal", "text": node.get("text")})
            break
        spec = node["check"]
        result = check(spec.get("modifier", 0), spec.get("difficulty", 10),
                       seed + step, spec.get("label", node_id))
        outcome = result["outcome"]
        branch = node.get("branches", {}).get(outcome) or node.get("branches", {}).get("success" if outcome != "failure" else "failure")
        events.append({"type": "event", "kind": "story_route_check", "node": node_id,
                       "roll": result, "validatorStatus": "proposed", "deltas": []})
        if branch and branch.get("clock"):
            clock = branch["clock"]
            advance = clock_advance(clock["name"], state["clocks"].get(clock["name"], 0), clock.get("add", 1))
            state["clocks"][clock["name"]] = advance["to"]
            events.append({"type": "event", "kind": "clock_change", "clock": advance,
                           "validatorStatus": "proposed", "deltas": []})
        next_node = branch["next"] if branch else None
        path.append({"node": node_id, "via": outcome, "roll": result["roll"],
                     "margin": result["margin"], "next": next_node})
        if not next_node or next_node not in graph:
            node_id = next_node; break
        node_id = next_node
    return {"path": path, "events": events, "finalNode": node_id, "state": state}

DEMO_GRAPH = {
    "toll_gate": {"check": {"label": "Savvy Trader toll dispute", "modifier": 5, "difficulty": 12},
                  "branches": {"strong_success": {"next": "broker_debt"},
                               "success": {"next": "locker_swap"},
                               "failure": {"next": "description_taken",
                                           "clock": {"name": "heat", "add": 1}}}},
    "description_taken": {"conditionalBranches": [
        {"condition": {"kind": "clock_at_least", "clock": "heat", "value": 3}, "next": "warrant_pattern"},
        {"condition": None, "next": "locker_swap"}]},
    "locker_swap": {"text": "Locker swap during queue surge, ledger truth hidden."},
    "broker_debt": {"text": "Unsigned broker pays toll, debt unnamed."},
    "warrant_pattern": {"text": "Marshal Drem knows description, warrant pattern armed."},
}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--heat", type=int, default=2); args = ap.parse_args()
    state = {"clocks": {"heat": args.heat, "toxicity": 0}, "discoveredIds": [],
             "standing": {}, "resources": {}}
    print(json.dumps(route(DEMO_GRAPH, "toll_gate", state, args.seed), indent=2))

if __name__ == "__main__":
    main()
