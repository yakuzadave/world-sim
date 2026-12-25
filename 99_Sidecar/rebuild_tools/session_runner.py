"""Session runner. Scene, check, event, rest, summary loop."""
import argparse, json, random
from campaign_state import new_state, apply_event
from scene_director import direct

def run(location_id="location.red_ledger_countinghouse", seed=7, modifier=5, difficulty=10):
    rng = random.Random(seed)
    state = new_state()
    scene = direct(location_id, heat=2, seed=seed)
    roll = rng.randint(1, 20)
    total, margin = roll + modifier, roll + modifier - difficulty
    event = {"id": "event.session.1", "kind": "check",
             "deltas": [{"kind": "clock", "clock": "heat", "amount": 1, "reason": "public witnesses"}]}
    state, result = apply_event(state, event)
    rest = {"stamina": 3, "morale": 2, "focus": 2, "wounds": 0}
    return {"scene": scene, "check": {"roll": roll, "modifier": modifier,
            "total": total, "difficulty": difficulty, "margin": margin,
            "success": margin >= 0},
            "eventResult": result, "state": state, "restRecovery": rest,
            "summary": "Heat moved for stated reason, next pressure named in scene proposals."}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--location", default="location.red_ledger_countinghouse")
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    print(json.dumps(run(args.location, args.seed), indent=2))

if __name__ == "__main__":
    main()
