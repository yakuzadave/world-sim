"""Live loop. Scene specs in, committed campaign state out.

Chains agent_runtime scenes into one session: each scene runs the
prompt chain graph against the state the previous scene committed,
with its own derived seed. A scene that does not commit stops the
loop. The returned state is the last committed state, never a half
applied scene, and later scenes do not run on a rejected base.

Handlers pass through to agent_runtime, so a live model caller can
replace any node without changing the loop, the validator gate, or
the log shape. Validator repair stays inside agent_runtime: one
attempt, leaks and missing clock reasons only. Hidden fact text
never enters a prompt, a log entry, or this result. Fact truths are
validator input only.

Scene spec keys, all optional: locationId, action, modifier,
difficulty, quest, eventOverride, factTruths, repairReason.
"""
import argparse
import copy
import json
from pathlib import Path

from agent_runtime import run as run_scene, write_log
from campaign_state import new_state

DEFAULT_SCENES = [
    {"action": "negotiate"},
    {"action": "press the ledger clerk"},
    {"action": "leave by the canal stair"},
]


def run_loop(scenes=None, seed=7, state=None, handlers=None,
             location_id="location.red_ledger_countinghouse",
             modifier=5, difficulty=10, quest="bribery ledger"):
    """Run scene specs in order until one fails to commit.

    Returns status (committed when every scene committed, otherwise
    the failing scene status), per scene results without state
    copies, the combined execution log with scene numbers, totals
    for repairs and revises, and the last committed state.
    """
    scenes = list(scenes) if scenes is not None else list(DEFAULT_SCENES)
    current = copy.deepcopy(state) if state else new_state()
    results = []
    combined_log = []
    status = "committed"
    for index, spec in enumerate(scenes, start=1):
        spec = spec or {}
        result = run_scene(
            location_id=spec.get("locationId", location_id),
            seed=seed + index - 1,
            action=spec.get("action", "negotiate"),
            modifier=spec.get("modifier", modifier),
            difficulty=spec.get("difficulty", difficulty),
            quest=spec.get("quest", quest),
            state=current,
            handlers=handlers,
            event_override=spec.get("eventOverride"),
            fact_truths=spec.get("factTruths"),
            repair_reason=spec.get(
                "repairReason", "scene pressure stated by director"))
        for entry in result["log"]:
            combined_log.append(dict(entry, scene=index,
                                     seq=len(combined_log) + 1))
        results.append({
            "scene": index, "status": result["status"],
            "action": spec.get("action", "negotiate"),
            "check": result["check"], "event": result["event"],
            "validation": result["validation"],
            "rendered": result["rendered"],
            "summary": result["summary"],
            "repairs": result["repairs"], "revises": result["revises"],
            "clocks": dict(result["state"]["clocks"]),
        })
        if result["status"] != "committed":
            status = result["status"]
            break
        current = result["state"]
    return {"status": status,
            "scenesRun": len(results),
            "scenesCommitted": sum(1 for r in results
                                   if r["status"] == "committed"),
            "repairs": sum(r["repairs"] for r in results),
            "revises": sum(r["revises"] for r in results),
            "results": results, "log": combined_log, "state": current}


def save_state(state, path):
    Path(path).write_text(json.dumps(state, indent=2) + "\n",
                          encoding="utf-8")
    return path


def load_state(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser(description="Vantarum live loop")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--location",
                    default="location.red_ledger_countinghouse")
    ap.add_argument("--modifier", type=int, default=5)
    ap.add_argument("--difficulty", type=int, default=10)
    ap.add_argument("--quest", default="bribery ledger")
    ap.add_argument("--actions",
                    help="comma separated actions, one scene each")
    ap.add_argument("--scenes-file",
                    help="JSON list of scene specs, overrides actions")
    ap.add_argument("--state-file",
                    help="load campaign state JSON, save it back after")
    ap.add_argument("--log-file", help="write combined log as JSONL")
    args = ap.parse_args()
    if args.scenes_file:
        scenes = json.loads(Path(args.scenes_file).read_text(
            encoding="utf-8"))
    elif args.actions:
        scenes = [{"action": action.strip()}
                  for action in args.actions.split(",") if action.strip()]
    else:
        scenes = None
    state = load_state(args.state_file) if args.state_file else None
    result = run_loop(scenes=scenes, seed=args.seed, state=state,
                      location_id=args.location, modifier=args.modifier,
                      difficulty=args.difficulty, quest=args.quest)
    if args.log_file:
        result["logEntriesWritten"] = write_log(args.log_file,
                                                result["log"])
    if args.state_file:
        save_state(result["state"], args.state_file)
        result["stateFile"] = args.state_file
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "committed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
