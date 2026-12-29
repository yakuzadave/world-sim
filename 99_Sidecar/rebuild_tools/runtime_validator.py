"""Runtime event validator. Agents propose, Python validates.

Event shape: id, kind, deltas list, narration, visibleFactIds,
hiddenFactIds. Deltas: clock, resource, standing, fact, debt, quest.
"""
import argparse, json

CLOCKS = {"heat", "toxicity"}
THRESHOLDS = {3: "complication", 6: "faction_or_impairment", 10: "crisis"}
DELTA_KINDS = {"clock", "resource", "standing", "fact", "debt",
               "quest"}

def validate(event, state=None):
    errors = []
    state = state or {}
    if not event.get("id"):
        errors.append({"code": "missing_id", "detail": "event id required"})
    if not event.get("kind"):
        errors.append({"code": "missing_kind", "detail": "event kind required"})
    narration = event.get("narration", "")
    for fact_id in event.get("hiddenFactIds", []):
        truth = (state.get("factTruths") or {}).get(fact_id, "")
        if truth and truth in narration:
            errors.append({"code": "hidden_leak", "detail": fact_id})
        if fact_id in event.get("visibleFactIds", []):
            errors.append({"code": "hidden_visible_overlap", "detail": fact_id})
    fired = []
    for delta in event.get("deltas", []):
        kind = delta.get("kind")
        if kind not in DELTA_KINDS:
            errors.append({"code": "unknown_delta", "detail": str(kind)}); continue
        if kind == "clock":
            clock = delta.get("clock")
            if clock not in CLOCKS:
                errors.append({"code": "unknown_clock", "detail": str(clock)}); continue
            if not delta.get("reason"):
                errors.append({"code": "clock_reason_required", "detail": clock})
            before = (state.get("clocks") or {}).get(clock, 0)
            after = before + delta.get("amount", 0)
            if not 0 <= after <= 10:
                errors.append({"code": "clock_out_of_range", "detail": f"{clock} {after}"})
            for threshold, name in THRESHOLDS.items():
                if before < threshold <= after:
                    fired.append({"clock": clock, "threshold": threshold, "fiction": name})
            if after == 10:
                fired.append({"clock": clock, "threshold": 10, "fiction": "crisis_reset_6"})
        if kind == "quest":
            position = delta.get("position")
            if position is not None:
                quest_id = position.get("questId") or ""
                graph_id = position.get("graphId") or ""
                step = position.get("step")
                path = position.get("path")
                if not quest_id.startswith("quest."):
                    errors.append({"code": "quest_id_invalid",
                                   "detail": quest_id})
                if not graph_id.startswith("quest_branch."):
                    errors.append({"code": "quest_graph_invalid",
                                   "detail": graph_id})
                if quest_id[6:] != graph_id[13:]:
                    errors.append({"code": "quest_pair_mismatch",
                                   "detail": f"{quest_id} {graph_id}"})
                if not position.get("nodeId"):
                    errors.append({"code": "quest_node_required",
                                   "detail": quest_id})
                if not isinstance(position.get("seed"), int) or isinstance(
                        position.get("seed"), bool):
                    errors.append({"code": "quest_seed_invalid",
                                   "detail": quest_id})
                if not isinstance(step, int) or isinstance(step, bool) \
                        or step < 0 or not isinstance(path, list) \
                        or step != len(path):
                    errors.append({"code": "quest_step_invalid",
                                   "detail": quest_id})
        if kind == "fact" and delta.get("to") not in ("suspected", "discovered"):
            errors.append({"code": "fact_state_invalid", "detail": str(delta.get("to"))})
    return {"valid": not errors, "errors": errors, "firedThresholds": fired,
            "repairAttemptsAllowed": 1}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--event", required=True, help="JSON event")
    ap.add_argument("--state", default="{}", help="JSON state")
    args = ap.parse_args()
    print(json.dumps(validate(json.loads(args.event), json.loads(args.state)), indent=2))

if __name__ == "__main__":
    main()
