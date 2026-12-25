"""Multi scene runner transcript campaign state persistence."""
import argparse, json
from story_router import route, DEMO_GRAPH
from trigger_engine import evaluate

def run(seed=7, heat=2):
    state = {"clocks": {"heat": heat, "toxicity": 0}, "discoveredIds": [],
             "standing": {}, "resources": {"stamina": 7, "morale": 7, "focus": 7}}
    result = route(DEMO_GRAPH, "toll_gate", state, seed)
    triggers = evaluate(result["state"])
    transcript = ["# Session Transcript", ""]
    for step in result["path"]:
        transcript.append(f"- {step['node']} via {step['via']} next {step.get('next')}")
    transcript.append(f"- triggers fired {len(triggers)}")
    return {"route": result, "triggers": triggers, "transcript": "\n".join(transcript)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args(); print(json.dumps(run(args.seed), indent=2))

if __name__ == "__main__":
    main()
