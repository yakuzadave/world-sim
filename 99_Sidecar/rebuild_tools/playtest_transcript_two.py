"""Quest branch playtest transcript, queue item 90.

Routes the bribery ledger branch graph at seed 7, then runs the
routed path through live_loop as scenes. The router proposes, the
loop validates and commits. Seed 7 lands success at locker_swap,
so the terminal is costly_win, the branch where the swap works
and the checkpoint clerk keeps a description.

Scene two plays that terminal cost. It proposes narration
carrying a hidden fact truth plus a heat delta with no reason,
so the validator must reject, repair once, and commit the
withheld version. The truth string is validator input only. It
never enters the transcript, the score, or the printed summary,
and build_transcript asserts that, same gate as item 79.

Rubric scoring follows RUBRIC.md: each criterion 0 to 3, accept
at average 2.0 with no zero gate. Narration scores 1 on purpose.
Deterministic handlers prove routing, validation, and repair,
not prose. The model caller adapter exists since item 86, but no
external call runs without Dave approval, so prose stays unproven
here by design.
"""
import argparse
import copy
import json
from pathlib import Path

from live_loop import run_loop
from quest_branches import load_graphs, validate_graph
from story_router import route

ROOT = Path(__file__).resolve().parent.parent
GRAPH_NAME = "bribery_ledger"
TRUTH = "the clerk sold the description before the queue moved"
FACT_ID = "fact.checkpoint.description_sold"


def routed_path(seed=7):
    graph = load_graphs()[GRAPH_NAME]
    errors = validate_graph(GRAPH_NAME, graph)
    assert not errors, f"branch graph invalid: {errors}"
    state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
             "standing": {}, "resources": {}}
    result = route(graph["nodes"], graph["start"],
                   copy.deepcopy(state), seed=seed)
    return graph, result


def scenes(graph, routed):
    check = graph["nodes"][graph["start"]]["check"]
    leak = {"id": "event.branch.leak", "kind": "check",
            "deltas": [{"kind": "clock", "clock": "heat", "amount": 1}],
            "narration": f"The clerk smiles like {TRUTH}.",
            "visibleFactIds": [FACT_ID], "hiddenFactIds": [FACT_ID]}
    return [
        {"action": "swap locker contents during toll dispute",
         "modifier": check["modifier"],
         "difficulty": check["difficulty"]},
        {"action": "face the checkpoint clerk",
         "eventOverride": leak, "factTruths": {FACT_ID: TRUTH}},
        {"action": "leave the toll queue with the receipt marked"},
    ]


def score(graph, routed, result, repeat):
    scene_two = [e for e in result["log"] if e["scene"] == 2]
    nodes = [e["node"] for e in scene_two]
    delta = result["results"][1]["event"]["deltas"][0]
    seqs = [e["seq"] for e in result["log"]]
    first = routed["path"][0]
    criteria = {
        "branchRoute": 3 if routed["finalNode"] == "costly_win"
        and first["via"] == "success" else 0,
        "committedScenes": 3 if result["scenesCommitted"] == 3 else 0,
        "hiddenLeak": 3 if TRUTH not in json.dumps(result)
        and "[withheld]" in result["results"][1]["rendered"] else 0,
        "validatorRepair": 3 if result["repairs"] == 1
        and nodes.count("validator") == 2
        and nodes.count("repair") == 1 else 0,
        "clockReason": 3 if delta.get("reason") else 0,
        "logIntegrity": 3 if seqs == list(range(1, len(seqs) + 1)) else 0,
        "determinism": 3 if result["log"] == repeat["log"]
        and result["state"] == repeat["state"] else 0,
        "narration": 1,
    }
    average = round(sum(criteria.values()) / len(criteria), 2)
    gates = [v for k, v in criteria.items() if k != "narration"]
    return {"criteria": criteria, "average": average,
            "accept": average >= 2.0 and all(g > 0 for g in gates),
            "promotionReady": average >= 2.5 and all(g > 0 for g in gates)}


def build_transcript(seed=7):
    graph, routed = routed_path(seed=seed)
    specs = scenes(graph, routed)
    result = run_loop(scenes=specs, seed=seed)
    repeat = run_loop(scenes=scenes(graph, routed), seed=seed)
    transcript = {
        "seed": seed, "status": result["status"],
        "questId": graph["questId"], "graphId": graph["id"],
        "graphStatus": graph["status"],
        "route": {"path": routed["path"],
                  "finalNode": routed["finalNode"],
                  "proposedEvents": len(routed["events"])},
        "scenesRun": result["scenesRun"],
        "scenesCommitted": result["scenesCommitted"],
        "repairs": result["repairs"], "revises": result["revises"],
        "logEntries": len(result["log"]),
        "finalClocks": result["state"]["clocks"],
        "eventLog": result["state"]["eventLog"],
        "scenes": result["results"],
        "log": result["log"],
        "rubric": score(graph, routed, result, repeat),
    }
    assert TRUTH not in json.dumps(transcript), "hidden truth leaked"
    return transcript


def render_markdown(transcript):
    path = transcript["route"]["path"]
    terminal = path[-1]
    lines = [
        "---",
        "id: vantarum.synthesis.playtest_quest_branch_45",
        "type: synthesis",
        "name: Quest Branch Playtest Transcript",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "received: 2026-12-27",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "tags:",
        "  - vantarum/synthesis",
        "  - vantarum/playtest",
        "---",
        "",
        "# Quest Branch Playtest Transcript",
        "",
        "Queue item 90, run 2026-12-27. The bribery ledger branch "
        "graph routed at seed "
        f"{transcript['seed']} through tools/story_router.py, then "
        "the routed path played as three scenes through "
        "tools/live_loop.py with deterministic handlers. The router "
        "proposes, the loop validates and commits. Scene two plays "
        "the terminal cost and proposes narration carrying a hidden "
        "fact truth plus a heat delta with no reason. The validator "
        "rejects, repairs once, and commits the withheld version. "
        "The truth string appears nowhere in this file, the "
        "execution log, or the committed state. Generator: "
        "tools/playtest_transcript_two.py, which asserts that "
        "before returning.",
        "",
        "## Branch route",
        "",
    ]
    for step in path:
        if step["via"] == "terminal":
            lines.append(
                f"- {step['node']}, terminal. {step['text']}")
        else:
            lines.append(
                f"- {step['node']}, {step['via']}, roll "
                f"{step['roll']}, margin {step['margin']:+d}, next "
                f"{step['next']}.")
    lines += [
        "",
        f"Final node {transcript['route']['finalNode']}. Router "
        f"proposed {transcript['route']['proposedEvents']} event, "
        "validator status proposed. Nothing from the router "
        "commits on its own. The scenes below are the commit path.",
        "",
        "## Scenes",
        "",
    ]
    for scene in transcript["scenes"]:
        check = scene["check"]
        lines += [
            f"### Scene {scene['scene']}: {scene['action']}",
            "",
            f"Check {check['formula']} = {check['roll']} vs "
            f"{check['difficulty']}, margin {check['margin']:+d}, "
            f"{check['outcome']}. Event {scene['event']['id']}, "
            f"status {scene['status']}, repairs {scene['repairs']}, "
            f"clocks heat {scene['clocks']['heat']} toxicity "
            f"{scene['clocks']['toxicity']}.",
            "",
            f"Rendered: {scene['rendered']}",
            "",
        ]
    rubric = transcript["rubric"]
    lines += [
        "## Evidence",
        "",
        f"Branch terminal {terminal['node']} reached by the seed "
        "route, not picked by hand. Scenes committed "
        f"{transcript['scenesCommitted']} of "
        f"{transcript['scenesRun']}. Repairs "
        f"{transcript['repairs']}, revises {transcript['revises']}. "
        f"Execution log {transcript['logEntries']} entries, "
        "sequence contiguous, scene two validator rejected then "
        "repair then validator ok. Final clocks heat "
        f"{transcript['finalClocks']['heat']}, toxicity "
        f"{transcript['finalClocks']['toxicity']}. Event log "
        + ", ".join(transcript["eventLog"]) + ".",
        "",
        "Hidden leak check: truth absent from route, result, log, "
        "state, and this transcript. Rendered scene two carries "
        "the withheld marker in place of the truth. The repaired "
        "heat delta carries the director reason the proposal "
        "omitted, so the costly win cost lands as a validated "
        "clock change, not as narration alone.",
        "",
        "## Rubric",
        "",
    ]
    for name, value in rubric["criteria"].items():
        lines.append(f"- {name}: {value} of 3")
    lines += [
        "",
        f"Average {rubric['average']}, accept "
        f"{str(rubric['accept']).lower()}, promotion ready "
        f"{str(rubric['promotionReady']).lower()}. Narration "
        "scores 1 by design. Deterministic handlers prove the "
        "branch route, the gate, and the repair, not the prose. "
        "The model caller adapter from item 86 can carry prose "
        "behind the same handlers, but no external call runs "
        "without Dave approval. This transcript stays draft "
        "bespoke only until Dave promotes it.",
        "",
    ]
    text = "\n".join(lines)
    assert TRUTH not in text, "hidden truth leaked into markdown"
    return text


def main():
    ap = argparse.ArgumentParser(description="Quest branch transcript")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--out",
                    default=str(ROOT / "playtest-quest-branch-45.md"))
    args = ap.parse_args()
    transcript = build_transcript(seed=args.seed)
    Path(args.out).write_text(render_markdown(transcript),
                              encoding="utf-8")
    summary = {k: transcript[k] for k in
               ("seed", "status", "questId", "graphId", "route",
                "scenesRun", "scenesCommitted", "repairs", "revises",
                "logEntries", "finalClocks", "eventLog", "rubric")}
    summary["out"] = args.out
    print(json.dumps(summary, indent=2))
    return 0 if transcript["status"] == "committed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
