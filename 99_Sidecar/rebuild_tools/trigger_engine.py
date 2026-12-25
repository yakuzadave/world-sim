"""Trigger engine condition kinds arming cooldowns allowlist."""
import json
from corpus_loader import by_type

ALLOWLIST = {"increase_pressure","call_for_skill","surface_faction",
"create_complication","flag","introduce_threat","propagate_rumor",
"create_opportunity_or_pressure","reset_pressure"}

def evaluate(state, scene=1):
    fired = []
    for trigger in by_type("trigger"):
        if not trigger.get("armedByDefault", True):
            continue
        cooldown_until = state.get("triggerCooldowns", {}).get(trigger["id"], 0)
        if scene < cooldown_until:
            continue
        kind = trigger.get("conditionKind")
        if kind == "clock_threshold":
            clock = "heat" if "heat" in trigger["id"] else "toxicity"
            threshold = trigger.get("thresholdAt", 3)
            if state.get("clocks", {}).get(clock, 0) >= threshold:
                fired.append({"id": trigger["id"], "name": trigger.get("name"),
                              "function": trigger.get("scriptFunction"),
                              "allowed": trigger.get("scriptFunction") in ALLOWLIST,
                              "cooldownScenes": trigger.get("cooldownScenes", 2)})
    return fired

if __name__ == "__main__":
    print(json.dumps(evaluate({"clocks": {"heat": 6, "toxicity": 3}}), indent=2))
