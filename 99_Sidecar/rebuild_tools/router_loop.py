"""Router events into the live loop, queue item 95.

story_router proposes. Its events are not campaign events: the check
event carries empty deltas, a clock change arrives as its own
proposed event with no reason, and the router applies the clock to
its working state while routing. Hand turning that into loop scenes
is what playtest_transcript_two did for one graph at one seed.

This adapter does the turn in code. Each routed check becomes one
loop scene whose eventOverride is a campaign event: deterministic
id, the branch clock folded in as a clock delta with the setback
note as its reason, narration from the check label and outcome.
The terminal node becomes a final scene carrying its text. A
conditional step adds no scene of its own; it is recorded on the
terminal scene action, condition kind and target only, never a
fact truth. Unknown router event kinds and a clock change with no
preceding check raise instead of being guessed at.

run_router_loop routes on a copy mapped from campaign state, so
the caller state is never mutated by routing, then plays the
scenes through live_loop from that same state. The commit path is
asserted in code: every scene committed, no repairs, one validator
ok and one commit per scene, the event log holding exactly the
scene event ids in order, and final clocks equal to the clocks
the router reached. A router clock therefore lands once, through
the validator, not once in routing and again in the loop.
"""
import argparse
import copy
import json

from campaign_state import new_state
from live_loop import run_loop
from quest_branches import load_graphs, validate_graph
from story_router import route


def router_state(state):
    """Campaign state mapped to the router working shape, copied."""
    return {"clocks": dict(state.get("clocks", {})),
            "discoveredIds": list(state.get("discoveredFactIds", [])),
            "standing": dict(state.get("factionStanding", {})),
            "resources": dict(state.get("resources", {}))}


def _slug(text):
    return "".join(ch if ch.isalnum() else "_" for ch in text).strip("_")


def scenes_from_route(graph, routed, seed=7, event_suffix=None):
    """Loop scene specs from a routed branch graph.

    One scene per routed check, clock changes folded into that
    check event, then one terminal scene. Raises ValueError on a
    router event shape this adapter does not know.
    """
    quest = _slug(graph.get("questId", "quest.unknown"))
    suffix = f".{_slug(event_suffix)}" if event_suffix else ""
    specs = []
    pending = None
    for event in routed.get("events", []):
        kind = event.get("kind")
        if kind == "story_route_check":
            if pending is not None:
                specs.append(pending)
            node_id = event["node"]
            spec = graph["nodes"][node_id]["check"]
            roll = event["roll"]
            pending = {
                "action": spec.get("label", node_id),
                "modifier": spec.get("modifier", 0),
                "difficulty": spec.get("difficulty", 10),
                "quest": graph.get("questId", quest),
                "routerNode": node_id,
                "routerRoll": roll["roll"],
                "routerOutcome": roll["outcome"],
                "eventOverride": {
                    "id": f"event.router.{quest}.{node_id}.{seed}{suffix}",
                    "kind": "check",
                    "deltas": [],
                    "narration": f"{spec.get('label', node_id)}: "
                                 f"{roll['outcome']}.",
                    "visibleFactIds": [], "hiddenFactIds": []}}
        elif kind == "clock_change":
            if pending is None:
                raise ValueError("clock_change with no preceding check")
            clock = event["clock"]
            reason = graph.get("setbackNote") or (
                f"branch clock change at {pending['routerNode']}")
            # A crisis reset lands the router clock on 6. The delta
            # still carries the climb to 10, so the validator fires
            # the crisis threshold and campaign state resets to 6.
            amount = (10 - clock["from"] if clock.get("reset")
                      else clock["to"] - clock["from"])
            pending["eventOverride"]["deltas"].append(
                {"kind": "clock", "clock": clock["clock"],
                 "amount": amount, "reason": reason})
        else:
            raise ValueError(f"unknown router event kind: {kind!r}")
    if pending is not None:
        specs.append(pending)
    terminal = routed["path"][-1] if routed.get("path") else None
    if terminal and terminal.get("via") == "terminal":
        via = [step for step in routed["path"]
               if step.get("via") == "conditional"]
        action = f"reach {terminal['node']}"
        if via:
            kinds = ", ".join(
                (step.get("condition") or {}).get("kind", "fallback")
                for step in via)
            action = f"{action} via conditional {kinds}"
        specs.append({
            "action": action,
            "quest": graph.get("questId", quest),
            "routerNode": terminal["node"],
            "routerOutcome": "terminal",
            "eventOverride": {
                "id": f"event.router.{quest}.{terminal['node']}.{seed}{suffix}",
                "kind": "story_route_terminal",
                "deltas": [],
                "narration": terminal.get("text") or terminal["node"],
                "visibleFactIds": [], "hiddenFactIds": []}})
    if not specs:
        raise ValueError("routed path produced no scenes")
    return specs


def run_router_loop(graph, seed=7, state=None, handlers=None,
                    location_id="location.red_ledger_countinghouse",
                    event_suffix=None):
    """Route one branch graph and commit it through the live loop.

    Returns the route, the scene specs, and the loop result.
    Raises AssertionError when the validator commit path does not
    hold, so a caller cannot mistake a rejected scene for a route
    that landed.
    """
    current = copy.deepcopy(state) if state else new_state()
    routed = route(graph["nodes"], graph["start"],
                   router_state(current), seed=seed)
    specs = scenes_from_route(graph, routed, seed=seed,
                              event_suffix=event_suffix)
    result = run_loop(scenes=specs, seed=seed, state=current,
                      handlers=handlers, location_id=location_id)
    event_ids = [spec["eventOverride"]["id"] for spec in specs]
    nodes = [entry["node"] for entry in result["log"]]
    validator_ok = sum(1 for entry in result["log"]
                       if entry["node"] == "validator"
                       and entry["status"] == "ok")
    assert result["status"] == "committed", result["status"]
    assert result["scenesCommitted"] == len(specs)
    assert result["repairs"] == 0, "router scenes needed repair"
    assert validator_ok == len(specs), "validator ok per scene"
    assert nodes.count("commit") == len(specs), "commit per scene"
    assert result["state"]["eventLog"][-len(event_ids):] == event_ids
    assert result["state"]["clocks"] == routed["state"]["clocks"], (
        result["state"]["clocks"], routed["state"]["clocks"])
    return {"seed": seed, "questId": graph.get("questId"),
            "graphId": graph.get("id"),
            "finalNode": routed["finalNode"],
            "route": {"path": routed["path"],
                      "proposedEvents": len(routed["events"])},
            "scenes": specs, "result": result}


def main():
    ap = argparse.ArgumentParser(description="Router into live loop")
    ap.add_argument("--graph", default="bribery_ledger")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--heat", type=int, default=0)
    ap.add_argument("--toxicity", type=int, default=0)
    args = ap.parse_args()
    graph = load_graphs()[args.graph]
    errors = validate_graph(args.graph, graph)
    if errors:
        print(json.dumps({"graph": args.graph, "errors": errors},
                         indent=2))
        return 1
    state = new_state()
    state["clocks"] = {"heat": args.heat, "toxicity": args.toxicity}
    played = run_router_loop(graph, seed=args.seed, state=state)
    result = played["result"]
    print(json.dumps({
        "graph": args.graph, "seed": args.seed,
        "finalNode": played["finalNode"],
        "path": played["route"]["path"],
        "proposedEvents": played["route"]["proposedEvents"],
        "scenes": len(played["scenes"]),
        "status": result["status"],
        "scenesCommitted": result["scenesCommitted"],
        "repairs": result["repairs"],
        "finalClocks": result["state"]["clocks"],
        "eventLog": result["state"]["eventLog"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
