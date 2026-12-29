"""Campaign state. Apply only validated events."""
import argparse, json
from pathlib import Path
from runtime_validator import validate

def new_state(campaign_id="campaign.vantarum"):
    return {"id": campaign_id, "clocks": {"heat": 0, "toxicity": 0},
            "discoveredFactIds": [], "suspectedFactIds": [],
            "factionStanding": {}, "debts": [], "armedTriggerIds": [],
            "cooldowns": {}, "resources": {}, "activeQuest": None,
            "lastEventId": None,
            "eventLog": []}

def apply_event(state, event):
    result = validate(event, state)
    if not result["valid"]:
        return state, result
    for delta in event.get("deltas", []):
        kind = delta["kind"]
        if kind == "clock":
            clock = delta["clock"]
            state["clocks"][clock] = state["clocks"].get(clock, 0) + delta.get("amount", 0)
            if state["clocks"][clock] >= 10:
                state["clocks"][clock] = 6
        elif kind == "fact":
            target = "discoveredFactIds" if delta["to"] == "discovered" else "suspectedFactIds"
            if delta["factId"] not in state[target]:
                state[target].append(delta["factId"])
            if delta["to"] == "discovered" and delta["factId"] in state["suspectedFactIds"]:
                state["suspectedFactIds"].remove(delta["factId"])
        elif kind == "standing":
            f = delta["factionId"]
            state["factionStanding"][f] = state["factionStanding"].get(f, 0) + delta.get("amount", 0)
        elif kind == "debt":
            state["debts"].append({"creditorId": delta.get("creditorId"),
                                    "amount": delta.get("amount"), "reason": delta.get("reason")})
        elif kind == "quest":
            state["activeQuest"] = delta.get("position")
        elif kind == "resource":
            r = delta["resource"]
            state["resources"][r] = state["resources"].get(r, 0) + delta.get("amount", 0)
    state["lastEventId"] = event["id"]
    state["eventLog"].append(event["id"])
    return state, result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-file")
    ap.add_argument("--event", required=True)
    args = ap.parse_args()
    state = json.loads(Path(args.state_file).read_text()) if args.state_file else new_state()
    state, result = apply_event(state, json.loads(args.event))
    print(json.dumps({"result": result, "state": state}, indent=2))
    if args.state_file and result["valid"]:
        Path(args.state_file).write_text(json.dumps(state, indent=2))

if __name__ == "__main__":
    main()
