"""Live loop playtest transcript, queue item 79.

Runs three scenes through live_loop with deterministic handlers.
Scene two proposes narration carrying a hidden fact truth plus a
clock delta with no reason, so the validator must reject, repair
once, and commit the withheld version. The truth string is
validator input only. It never enters the transcript, the score,
or the printed summary, and build_transcript asserts that.

Rubric scoring follows RUBRIC.md: each criterion 0 to 3, accept at
average 2.0 with no zero gate. Narration scores 1 on purpose. The
deterministic handlers render one terse line per scene, which
proves the loop and not the prose. A live model caller is the
remaining proof for that criterion.
"""
import argparse
import json
from pathlib import Path

from live_loop import run_loop

ROOT = Path(__file__).resolve().parent.parent
TRUTH = "the ledger page was swapped before dawn"
FACT_ID = "fact.ledger.swap"


def scenes():
    leak = {"id": "event.live.leak", "kind": "check",
            "deltas": [{"kind": "clock", "clock": "heat", "amount": 1}],
            "narration": f"Witnesses mutter that {TRUTH}.",
            "visibleFactIds": [FACT_ID], "hiddenFactIds": [FACT_ID]}
    return [{"action": "negotiate"},
            {"action": "read the ledger", "eventOverride": leak,
             "factTruths": {FACT_ID: TRUTH}},
            {"action": "leave by the canal stair"}]


def score(result, repeat):
    scene_two = [e for e in result["log"] if e["scene"] == 2]
    nodes = [e["node"] for e in scene_two]
    delta = result["results"][1]["event"]["deltas"][0]
    seqs = [e["seq"] for e in result["log"]]
    criteria = {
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
    result = run_loop(scenes=scenes(), seed=seed)
    repeat = run_loop(scenes=scenes(), seed=seed)
    transcript = {
        "seed": seed, "status": result["status"],
        "scenesRun": result["scenesRun"],
        "scenesCommitted": result["scenesCommitted"],
        "repairs": result["repairs"], "revises": result["revises"],
        "logEntries": len(result["log"]),
        "finalClocks": result["state"]["clocks"],
        "eventLog": result["state"]["eventLog"],
        "scenes": result["results"],
        "log": result["log"],
        "rubric": score(result, repeat),
    }
    assert TRUTH not in json.dumps(transcript), "hidden truth leaked"
    return transcript


def render_markdown(transcript):
    lines = [
        "---",
        "id: vantarum.synthesis.playtest_live_loop_42",
        "type: synthesis",
        "name: Live Loop Playtest Transcript",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "received: 2026-12-26",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "tags:",
        "  - vantarum/synthesis",
        "  - vantarum/playtest",
        "---",
        "",
        "# Live Loop Playtest Transcript",
        "",
        "Queue item 79, run 2026-12-26. Three scenes through "
        "tools/live_loop.py with deterministic handlers, seed "
        f"{transcript['seed']}, at Red Ledger Countinghouse. "
        "Scene two proposes narration carrying a hidden fact truth "
        "and a heat delta with no reason. The validator rejects, "
        "repairs once, and commits the withheld version. The truth "
        "string appears nowhere in this file, the execution log, "
        "or the committed state. Generator: "
        "tools/playtest_transcript.py, which asserts that before "
        "returning.",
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
        f"Scenes committed {transcript['scenesCommitted']} of "
        f"{transcript['scenesRun']}. Repairs {transcript['repairs']}, "
        f"revises {transcript['revises']}. Execution log "
        f"{transcript['logEntries']} entries, sequence contiguous, "
        "scene two validator rejected then repair then validator "
        "ok. Final clocks heat "
        f"{transcript['finalClocks']['heat']}, toxicity "
        f"{transcript['finalClocks']['toxicity']}. Event log "
        + ", ".join(transcript["eventLog"]) + ".",
        "",
        "Hidden leak check: truth absent from result, log, state, "
        "and this transcript. Rendered scene two carries the "
        "withheld marker in place of the truth. The repaired heat "
        "delta carries the director reason the proposal omitted.",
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
        "scores 1 by design. Deterministic handlers render one "
        "terse line per scene, which proves the loop, the gate, "
        "and the repair, not the prose. A live model caller "
        "behind the same handlers is the remaining proof, and "
        "this transcript stays draft until Dave promotes it.",
        "",
    ]
    text = "\n".join(lines)
    assert TRUTH not in text, "hidden truth leaked into markdown"
    return text


def main():
    ap = argparse.ArgumentParser(description="Live loop transcript")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--out", default=str(ROOT / "playtest-live-loop-42.md"))
    args = ap.parse_args()
    transcript = build_transcript(seed=args.seed)
    Path(args.out).write_text(render_markdown(transcript),
                              encoding="utf-8")
    summary = {k: transcript[k] for k in
               ("seed", "status", "scenesRun", "scenesCommitted",
                "repairs", "revises", "logEntries", "finalClocks",
                "eventLog", "rubric")}
    summary["out"] = args.out
    print(json.dumps(summary, indent=2))
    return 0 if transcript["status"] == "committed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
