"""Recorded transport playtest, queue item 96.

Runs three seed 7 scenes through live_loop with the model caller
prose handlers, renderer and summarizer, backed by
RecordedFakeTransport. Director, faction, and NPC nodes stay
deterministic so the scene packet is real, and mechanics,
validator, and commit stay deterministic Python, per item 86.
No external call runs: the transport replays recorded replies,
an unrecorded node would raise, and constructing an external
caller without Dave approval is asserted to refuse.

Narration is rescored on the recorded prose. Earlier transcripts
scored narration 1 because deterministic handlers prove routing
and repair, not prose. Recorded prose that is distinct per scene,
concrete, and clean of hidden truth earns 2, meets. It cannot
earn 3 here: a recorded fixture proves the handler seam and the
guards, not a live model writing under pressure. That proof
still needs Dave approval for an external call.

The hidden truth is validator and guard input only. It never
enters a prompt, a recorded reply that reaches the loop, the
execution log, the committed state, or the transcript, and
build_transcript asserts that. A separate guard probe feeds a
recorded reply carrying the truth straight to the caller and
asserts the inbound guard rejects it before anything returns.
"""
import argparse
import json
from pathlib import Path

from live_loop import run_loop
from model_caller import (HiddenLeakError, ModelCallError,
                          ModelCaller, RecordedFakeTransport)

ROOT = Path(__file__).resolve().parent.parent
TRUTH = "the ledger clerk skims every third toll"
FACT_ID = "fact.countinghouse.toll_skim"
PROSE_NODES = ("renderer", "summarizer")

RECORDED = {
    "renderer": [
        "The countinghouse clerk weighs the receipt twice before "
        "stamping it, and the queue behind you pays for the pause "
        "in muttered tolls and shifted baskets.",
        "You press the ledger flat and name the missing column. "
        "The clerk answers with a smaller fee and a longer wait, "
        "which is how this desk charges for being caught.",
        "The canal stair is wet and unlit. You leave with the "
        "marked receipt folded into your cuff, owing the desk a "
        "favour it will remember longer than you will.",
    ],
    "summarizer": [
        "Receipt stamped after a public recount. The queue saw "
        "the pause, and the desk knows your face now.",
        "Missing column named, fee reduced, wait lengthened. "
        "The clerk kept the last word and the ledger.",
        "Left by the canal stair with the marked receipt. "
        "A favour is owed at the countinghouse desk.",
    ],
}

SCENES = [
    {"action": "negotiate the toll receipt",
     "factTruths": {FACT_ID: TRUTH}},
    {"action": "press the ledger clerk on the missing column",
     "factTruths": {FACT_ID: TRUTH}},
    {"action": "leave by the canal stair",
     "factTruths": {FACT_ID: TRUTH}},
]

PRESSURE_WORDS = ("pays", "fee", "wait", "owing", "favour",
                  "queue", "charge", "cost")


def run_recorded(seed=7):
    """One live loop pass on a fresh recorded transport."""
    fake = RecordedFakeTransport(RECORDED)
    caller = ModelCaller(transport=fake, forbidden_texts=[TRUTH])
    result = run_loop(scenes=[dict(spec) for spec in SCENES],
                      seed=seed, handlers=caller.handlers(PROSE_NODES))
    return result, fake, caller


def guard_probes():
    """Inbound leak rejected, external call refused, no network."""
    leak_fake = RecordedFakeTransport(
        {"renderer": f"The clerk admits {TRUTH}."})
    leak_caller = ModelCaller(transport=leak_fake,
                              forbidden_texts=[TRUTH])
    variables = {"events": "[]", "visible_facts": "toll paid",
                 "scene_packet": "{}", "campaign_state": "{}",
                 "quest": "bribery ledger", "hidden_count": 1,
                 "action": "negotiate", "modifier": 5,
                 "difficulty": 10, "faction": "none", "standing": 0,
                 "heat": 0, "npc": "none", "location": "countinghouse",
                 "event_log": "[]", "component": "runtime event"}
    inbound_blocked = False
    try:
        leak_caller.call("renderer", variables)
    except HiddenLeakError:
        inbound_blocked = True
    external_refused = False
    try:
        ModelCaller(transport=RecordedFakeTransport(RECORDED),
                    external=True)
    except ModelCallError:
        external_refused = True
    return {"inboundLeakBlocked": inbound_blocked,
            "externalRefusedWithoutApproval": external_refused}


def narration_score(rendered, summaries):
    """Recorded prose earns at most 2, meets, never exemplary.

    Checks are mechanical and stated, not taste: three distinct
    renders, each at least 80 characters, each naming a concrete
    pressure or cost, no withheld marker, three distinct
    summaries. All pass scores 2. Any failure scores 1, the
    deterministic transcript grade, so a thin fixture cannot
    inflate the rubric.
    """
    checks = {
        "distinctRenders": len(set(rendered)) == 3,
        "substantialRenders": all(len(text) >= 80 for text in rendered),
        "concretePressure": all(
            any(word in text.lower() for word in PRESSURE_WORDS)
            for text in rendered),
        "nothingWithheld": all("[withheld]" not in text
                               for text in rendered + summaries),
        "distinctSummaries": len(set(summaries)) == 3,
    }
    return (2 if all(checks.values()) else 1), checks


def score(result, repeat, fake, caller, probes):
    rendered = [scene["rendered"] for scene in result["results"]]
    summaries = [scene["summary"] for scene in result["results"]]
    narration, narration_checks = narration_score(rendered, summaries)
    seqs = [entry["seq"] for entry in result["log"]]
    criteria = {
        "committedScenes": 3 if result["scenesCommitted"] == 3 else 0,
        "recordedProseUsed": 3 if rendered == RECORDED["renderer"]
        and summaries == RECORDED["summarizer"] else 0,
        "hiddenLeak": 3 if TRUTH not in json.dumps(result)
        and TRUTH not in json.dumps(fake.requests) else 0,
        "guardProbes": 3 if all(probes.values()) else 0,
        "callLedger": 3 if len(caller.calls) == 6
        and all(set(call) == {"node", "model", "promptHash"}
                for call in caller.calls) else 0,
        "logIntegrity": 3 if seqs == list(range(1, len(seqs) + 1))
        else 0,
        "determinism": 3 if result["log"] == repeat["log"]
        and result["state"] == repeat["state"] else 0,
        "narration": narration,
    }
    average = round(sum(criteria.values()) / len(criteria), 2)
    gates = [value for name, value in criteria.items()
              if name != "narration"]
    return {"criteria": criteria, "narrationChecks": narration_checks,
            "average": average,
            "accept": average >= 2.0 and all(gate > 0 for gate in gates),
            "promotionReady": average >= 2.5
            and all(gate > 0 for gate in gates)}


def build_transcript(seed=7):
    result, fake, caller = run_recorded(seed=seed)
    repeat, _repeat_fake, _repeat_caller = run_recorded(seed=seed)
    probes = guard_probes()
    transcript = {
        "seed": seed, "status": result["status"],
        "transport": "recorded-fake", "externalCalls": 0,
        "proseNodes": list(PROSE_NODES),
        "scenesRun": result["scenesRun"],
        "scenesCommitted": result["scenesCommitted"],
        "repairs": result["repairs"], "revises": result["revises"],
        "logEntries": len(result["log"]),
        "finalClocks": result["state"]["clocks"],
        "eventLog": result["state"]["eventLog"],
        "modelCalls": caller.calls,
        "guardProbes": probes,
        "scenes": result["results"],
        "log": result["log"],
        "rubric": score(result, repeat, fake, caller, probes),
    }
    assert TRUTH not in json.dumps(transcript), "hidden truth leaked"
    assert TRUTH not in json.dumps(fake.requests), "truth in a prompt"
    return transcript


def render_markdown(transcript):
    lines = [
        "---",
        "id: vantarum.synthesis.playtest_recorded_transport_47",
        "type: synthesis",
        "name: Recorded Transport Playtest Transcript",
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
        "# Recorded Transport Playtest Transcript",
        "",
        "Queue item 96, run 2026-12-27. Three seed "
        f"{transcript['seed']} scenes through tools/live_loop.py "
        "with the model caller prose handlers, renderer and "
        "summarizer, backed by RecordedFakeTransport from "
        "tools/model_caller.py. Director, faction, and NPC nodes "
        "stay deterministic so the scene packet is real. "
        "Mechanics, validator, and commit stay deterministic "
        "Python. No external call ran: the transport replays "
        "recorded replies, and an external caller without Dave "
        "approval is asserted to refuse. Generator: "
        "tools/playtest_recorded_transport.py, which asserts the "
        "hidden truth appears in no prompt, log, state, or line "
        "of this file.",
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
            f"Summary: {scene['summary']}",
            "",
        ]
    rubric = transcript["rubric"]
    lines += [
        "## Evidence",
        "",
        f"Scenes committed {transcript['scenesCommitted']} of "
        f"{transcript['scenesRun']}. Repairs "
        f"{transcript['repairs']}, revises {transcript['revises']}. "
        f"Execution log {transcript['logEntries']} entries, "
        "sequence contiguous, identical on a repeat run with a "
        "fresh recorded transport. Model calls "
        f"{len(transcript['modelCalls'])}, three renderer and "
        "three summarizer, ledger carrying node, model, and "
        "prompt hash only. Final clocks heat "
        f"{transcript['finalClocks']['heat']}, toxicity "
        f"{transcript['finalClocks']['toxicity']}. Event log "
        + ", ".join(transcript["eventLog"]) + ".",
        "",
        "Guard probes: a recorded reply carrying the hidden "
        "truth was rejected by the inbound guard before anything "
        "returned, and an external caller constructed without "
        "approval refused before any transport ran. External "
        "calls this run: 0. The truth string appears nowhere in "
        "the prompts the transport recorded, the result, the "
        "log, the committed state, or this transcript.",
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
        "rescores from 1 to 2: the recorded prose is distinct "
        "per scene, substantial, and names a concrete pressure "
        "or cost in every render, with nothing withheld. It "
        "caps at 2 by design. A recorded fixture proves the "
        "handler seam, the guards, and the commit path under "
        "prose handlers, not a live model writing under "
        "pressure. That proof still needs Dave approval for an "
        "external call. This transcript stays draft bespoke "
        "only until Dave promotes it.",
        "",
    ]
    text = "\n".join(lines)
    assert TRUTH not in text, "hidden truth leaked into markdown"
    return text


def main():
    ap = argparse.ArgumentParser(
        description="Recorded transport playtest transcript")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument(
        "--out",
        default=str(ROOT / "playtest-recorded-transport-47.md"))
    args = ap.parse_args()
    transcript = build_transcript(seed=args.seed)
    Path(args.out).write_text(render_markdown(transcript),
                              encoding="utf-8")
    summary = {key: transcript[key] for key in
               ("seed", "status", "transport", "externalCalls",
                "proseNodes", "scenesRun", "scenesCommitted",
                "repairs", "revises", "logEntries", "finalClocks",
                "eventLog", "modelCalls", "guardProbes", "rubric")}
    summary["out"] = args.out
    print(json.dumps(summary, indent=2))
    return 0 if transcript["status"] == "committed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
