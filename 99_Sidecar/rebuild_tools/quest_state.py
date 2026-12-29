"""Save slot quest state, queue item 104.

A branch graph used to run start to terminal in one call. A session
that stops mid graph needs the position kept somewhere durable: the
quest and graph ids, the node the player is standing on, the seed,
how many nodes are already resolved, and the path taken. That
position now lives in campaign state as activeQuest, moves only
through a validated quest delta alongside any clock delta the branch
carries, and round trips through save slots.

Resume never rerolls. A check node rolls seed plus step, where step
counts nodes already resolved, matching story_router loop indexing.
Saving after the check and loading later lands on the setback node,
and the next advance resolves its conditional against current state
instead of rolling the check again. A terminal node stays the active
position until one more advance clears it, so a save taken on the
terminal text resumes there and completes cleanly.

Slot files keep the models shape, campaign dicts keep theirs. The
conversion here maps facts, standing, cooldowns, and the active
quest both ways. Event log entries keep their id as sceneId in slot
shape, since the Event model carries no id field of its own.
"""
import argparse
import copy
import json

from campaign_state import apply_event, new_state
from quest_branches import load_graphs, validate_graph
from router_loop import router_state
from story_router import condition_met
from vantarum_dice import check


def _slug(text):
    return "".join(ch if ch.isalnum() else "_" for ch in text).strip("_")


def validate_position(position, graph=None):
    """Errors for one active quest position, empty when sound."""
    errors = []
    if position is None:
        return errors
    if not isinstance(position, dict):
        return ["activeQuest must be an object or null"]
    quest_id = position.get("questId") or ""
    graph_id = position.get("graphId") or ""
    if not quest_id.startswith("quest."):
        errors.append("activeQuest questId needs the quest prefix")
    if not graph_id.startswith("quest_branch."):
        errors.append("activeQuest graphId needs the quest_branch prefix")
    if quest_id[6:] != graph_id[13:]:
        errors.append("activeQuest quest and graph ids must pair")
    if not position.get("nodeId"):
        errors.append("activeQuest nodeId required")
    seed = position.get("seed")
    if not isinstance(seed, int) or isinstance(seed, bool):
        errors.append("activeQuest seed must be an integer")
    step = position.get("step")
    if not isinstance(step, int) or isinstance(step, bool) or step < 0:
        errors.append("activeQuest step must be a count from zero")
    path = position.get("path")
    if not isinstance(path, list) or not all(
            isinstance(node, str) for node in path):
        errors.append("activeQuest path must list node ids")
    elif step != len(path):
        errors.append("activeQuest step must equal path length")
    plan = position.get("chainPlan")
    if plan is not None:
        index = position.get("chainIndex")
        if not isinstance(plan, list) or len(plan) < 2:
            errors.append("activeQuest chainPlan needs two or more steps")
        else:
            for entry in plan:
                if not isinstance(entry, dict):
                    errors.append("activeQuest chainPlan step must be an object")
                    continue
                eq = entry.get("questId") or ""
                eg = entry.get("graphId") or ""
                if not eq.startswith("quest.") or not eg.startswith(
                        "quest_branch.") or eq[6:] != eg[13:]:
                    errors.append("activeQuest chainPlan step ids must pair")
                es = entry.get("seed")
                if not isinstance(es, int) or isinstance(es, bool):
                    errors.append("activeQuest chainPlan seed must be an integer")
            if not isinstance(index, int) or isinstance(index, bool) \
                    or not 0 <= index < len(plan):
                errors.append("activeQuest chainIndex out of range")
            elif isinstance(plan[index], dict) and (
                    plan[index].get("questId") != quest_id
                    or plan[index].get("graphId") != graph_id
                    or plan[index].get("seed") != seed):
                errors.append("activeQuest chainPlan current step mismatch")
    elif position.get("chainIndex") is not None:
        errors.append("activeQuest chainIndex needs a chainPlan")
    if graph is not None:
        if graph.get("questId") != quest_id:
            errors.append("activeQuest questId does not match graph")
        if graph.get("id") != graph_id:
            errors.append("activeQuest graphId does not match graph")
        if position.get("nodeId") not in graph.get("nodes", {}):
            errors.append("activeQuest nodeId not in graph")
        for node in path or []:
            if node not in graph.get("nodes", {}):
                errors.append(f"activeQuest path node {node} not in graph")
    return errors


def _apply(state, event):
    state, result = apply_event(state, event)
    if not result["valid"]:
        raise ValueError(f"quest event rejected: {result['errors']}")
    return state, result


def _event(graph, node_id, seed, step, kind, deltas, narration,
           chain_index=None):
    quest = _slug(graph.get("questId", "quest.unknown"))
    suffix = f".chain{chain_index + 1}" if chain_index is not None else ""
    return {"id": f"event.quest.{quest}.{node_id}.{seed}.{step}{suffix}",
            "kind": kind, "deltas": deltas, "narration": narration,
            "visibleFactIds": [], "hiddenFactIds": []}


def start_quest(state, graph, seed=7, chain_plan=None, chain_index=None):
    """Open a quest at its start node. One active quest at a time."""
    if state.get("activeQuest"):
        raise ValueError("a quest is already active: "
                         + state["activeQuest"].get("questId", "?"))
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("quest seed must be an integer")
    position = {"questId": graph["questId"], "graphId": graph["id"],
                "nodeId": graph["start"], "seed": seed, "step": 0,
                "path": []}
    if chain_plan is not None:
        position["chainPlan"] = copy.deepcopy(chain_plan)
        position["chainIndex"] = chain_index
    errors = validate_position(position, graph)
    if errors:
        raise ValueError("; ".join(errors))
    event = _event(graph, graph["start"], seed, "start", "quest_start",
                   [{"kind": "quest", "position": position}],
                   f"Quest opened at {graph['start']}.",
                   chain_index=chain_index)
    state, _ = _apply(state, event)
    return state


def advance_quest(state, graph):
    """Resolve the node the active position stands on, one node only.

    Returns the state and a step record. Check nodes roll seed plus
    step, conditional nodes read current state, terminal nodes clear
    the active position. Clock and position land in one validated
    event, so a rejected clock never leaves the position moved.
    """
    position = state.get("activeQuest")
    if not position:
        raise ValueError("no active quest to advance")
    errors = validate_position(position, graph)
    if errors:
        raise ValueError("; ".join(errors))
    node_id = position["nodeId"]
    node = graph["nodes"][node_id]
    seed, step = position["seed"], position["step"]
    record = {"node": node_id, "step": step}
    deltas = []
    if "check" in node:
        spec = node["check"]
        roll = check(spec.get("modifier", 0), spec.get("difficulty", 10),
                     seed + step, spec.get("label", node_id))
        outcome = roll["outcome"]
        branch = node.get("branches", {}).get(outcome)
        if branch is None:
            raise ValueError(f"no branch for outcome {outcome}")
        record.update({"via": outcome, "roll": roll["roll"],
                       "margin": roll["margin"], "next": branch["next"]})
        clock = branch.get("clock")
        if clock:
            deltas.append({
                "kind": "clock", "clock": clock["name"],
                "amount": clock.get("add", 1),
                "reason": graph.get("setbackNote")
                or f"branch clock change at {node_id}"})
        narration = f"{spec.get('label', node_id)}: {outcome}."
        kind = "quest_check"
        next_node = branch["next"]
    elif node.get("conditionalBranches"):
        chosen = None
        for branch in node["conditionalBranches"]:
            if condition_met(branch.get("condition"), router_state(state)):
                chosen = branch
                break
        if chosen is None:
            raise ValueError(f"no conditional branch met at {node_id}")
        record.update({"via": "conditional",
                       "condition": chosen.get("condition"),
                       "next": chosen["next"]})
        narration = f"Setback at {node_id} resolves to {chosen['next']}."
        kind = "quest_conditional"
        next_node = chosen["next"]
    else:
        record.update({"via": "terminal", "text": node.get("text"),
                       "next": None})
        narration = node.get("text") or node_id
        kind = "quest_terminal"
        next_node = None
    if next_node is None:
        new_position = None
    else:
        new_position = dict(position, nodeId=next_node, step=step + 1,
                            path=list(position["path"]) + [node_id])
    deltas.append({"kind": "quest", "position": new_position})
    event = _event(graph, node_id, seed, step, kind, deltas, narration,
                   chain_index=position.get("chainIndex"))
    state, result = _apply(state, event)
    record["eventId"] = event["id"]
    record["firedThresholds"] = result["firedThresholds"]
    record["activeQuest"] = copy.deepcopy(state.get("activeQuest"))
    return state, record


def resume_quest(state, graph):
    """Validate a saved position against its graph, ready to advance.

    No roll happens here. The returned summary is what a session
    shows on load: quest, node, step, and path so far.
    """
    position = state.get("activeQuest")
    if not position:
        raise ValueError("no active quest to resume")
    errors = validate_position(position, graph)
    if errors:
        raise ValueError("; ".join(errors))
    node = graph["nodes"][position["nodeId"]]
    kind = ("check" if "check" in node else
            "conditional" if node.get("conditionalBranches")
            else "terminal")
    summary = {"questId": position["questId"],
               "graphId": position["graphId"],
               "nodeId": position["nodeId"], "nodeKind": kind,
               "seed": position["seed"], "step": position["step"],
               "path": list(position["path"])}
    if position.get("chainPlan") is not None:
        summary["chainIndex"] = position["chainIndex"]
        summary["chainLength"] = len(position["chainPlan"])
        summary["chainRemaining"] = [
            dict(entry) for entry in
            position["chainPlan"][position["chainIndex"] + 1:]]
    return summary


def run_to_terminal(state, graph, max_steps=10):
    """Advance until the terminal clears the active position."""
    records = []
    for _ in range(max_steps):
        if not state.get("activeQuest"):
            return state, records
        state, record = advance_quest(state, graph)
        records.append(record)
    raise ValueError("quest did not reach a terminal in max_steps")


def campaign_to_slot(state):
    """Campaign dict mapped to the save slot model shape."""
    return {
        "clocks": dict(state.get("clocks", {})),
        "discoveredIds": list(state.get("discoveredFactIds", [])),
        "suspectedIds": list(state.get("suspectedFactIds", [])),
        "standing": dict(state.get("factionStanding", {})),
        "debts": copy.deepcopy(state.get("debts", [])),
        "resources": dict(state.get("resources", {})),
        "triggerCooldowns": dict(state.get("cooldowns", {})),
        "activeQuest": copy.deepcopy(state.get("activeQuest")),
        "eventLog": [{"kind": "recorded", "sceneId": event_id}
                     for event_id in state.get("eventLog", [])],
    }


def slot_to_campaign(data):
    """Save slot model shape mapped back to a campaign dict."""
    if hasattr(data, "model_dump"):
        data = data.model_dump()
    state = new_state()
    state["clocks"] = dict(data.get("clocks") or {"heat": 0, "toxicity": 0})
    state["discoveredFactIds"] = list(data.get("discoveredIds") or [])
    state["suspectedFactIds"] = list(data.get("suspectedIds") or [])
    state["factionStanding"] = dict(data.get("standing") or {})
    state["debts"] = copy.deepcopy(data.get("debts") or [])
    state["resources"] = dict(data.get("resources") or {})
    state["cooldowns"] = dict(data.get("triggerCooldowns") or {})
    active = copy.deepcopy(data.get("activeQuest"))
    if isinstance(active, dict):
        for field in ("chainPlan", "chainIndex"):
            if active.get(field) is None:
                active.pop(field, None)
    state["activeQuest"] = active
    log = []
    for entry in data.get("eventLog") or []:
        if isinstance(entry, dict) and entry.get("sceneId"):
            log.append(entry["sceneId"])
        elif isinstance(entry, str):
            log.append(entry)
    state["eventLog"] = log
    state["lastEventId"] = log[-1] if log else None
    return state


def save_quest_slot(name, state, root=None):
    """Persist a campaign dict, active quest included, to a slot."""
    import save_slots
    return save_slots.save_slot(name, campaign_to_slot(state), root=root)


def load_quest_slot(name, root=None):
    """Load a slot back as a campaign dict, ready to resume."""
    import save_slots
    return slot_to_campaign(save_slots.load_slot(name, root=root))


def main():
    ap = argparse.ArgumentParser(description="Quest state resume demo")
    ap.add_argument("--graph", default="bribery_ledger")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--heat", type=int, default=2)
    args = ap.parse_args()
    graph = load_graphs()[args.graph]
    errors = validate_graph(args.graph, graph)
    if errors:
        print(json.dumps({"graph": args.graph, "errors": errors}, indent=2))
        return 1
    state = new_state()
    state["clocks"] = {"heat": args.heat, "toxicity": 0}
    state = start_quest(state, graph, seed=args.seed)
    state, first = advance_quest(state, graph)
    saved = campaign_to_slot(state)
    resumed = slot_to_campaign(saved)
    summary = resume_quest(resumed, graph)
    resumed, records = run_to_terminal(resumed, graph)
    print(json.dumps({
        "graph": args.graph, "seed": args.seed,
        "firstStep": first, "savedActiveQuest": saved["activeQuest"],
        "resumed": summary,
        "finalSteps": records,
        "finalClocks": resumed["clocks"],
        "activeQuestAfter": resumed["activeQuest"],
        "eventLog": resumed["eventLog"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
