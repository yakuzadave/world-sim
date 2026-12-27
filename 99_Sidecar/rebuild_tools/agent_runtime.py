"""Agent runtime loop. Prompt chain nodes in, execution log out.

Deterministic stand in for the multi agent runtime: each graph node
renders its prompt template, runs a handler, and appends one log entry.
Handlers are injectable, so a live model caller can replace a node
without changing the loop, the validator gate, or the log shape.

Rules carried from adopted defaults: agents propose, Python validates,
only validated events commit. Hidden facts travel as a count and as IDs
for the validator, never as text in a prompt, a log entry, or rendered
output. One repair attempt after a validator rejection, one revise
loop after a rubric revise, then the run stops with a named status.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path

from campaign_state import apply_event, new_state
from prompt_chain import GRAPH, TEMPLATES, render
from runtime_validator import validate
from scene_director import direct
from vantarum_dice import check as dice_check

MAX_STEPS = 32
MAX_REPAIRS = 1
MAX_REVISES = 1


def _prompt_hash(prompt):
    if not prompt:
        return None
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:12]


class ExecutionLog:
    """Append only log. Entries carry hashes and counts, not prompts."""

    def __init__(self):
        self.entries = []

    def add(self, node, status, branch=None, detail=None, prompt=None):
        entry = {"seq": len(self.entries) + 1, "node": node,
                 "template": node if node in TEMPLATES else None,
                 "status": status, "branch": branch,
                 "promptHash": _prompt_hash(prompt),
                 "detail": detail or {}}
        self.entries.append(entry)
        return entry

    def nodes(self):
        return [entry["node"] for entry in self.entries]


def write_log(path, entries):
    lines = [json.dumps(entry, sort_keys=True) for entry in entries]
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(lines)


def read_log(path):
    return [json.loads(line) for line in
            Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def _variables(node, ctx):
    state = ctx["state"]
    packet = ctx.get("packet") or {}
    faction_move = next((p for p in packet.get("proposals", [])
                         if p["kind"] == "faction_move"), {})
    npc_demand = next((p for p in packet.get("proposals", [])
                       if p["kind"] == "npc_demand"), {})
    return {
        "scene_packet": json.dumps(packet, sort_keys=True),
        "campaign_state": json.dumps(
            {"clocks": state["clocks"], "lastEventId": state["lastEventId"],
             "discoveredFactIds": state["discoveredFactIds"]}, sort_keys=True),
        "quest": ctx["quest"],
        "hidden_count": packet.get("hiddenFactCount", 0),
        "action": ctx["action"], "modifier": ctx["modifier"],
        "difficulty": ctx["difficulty"],
        "faction": faction_move.get("factionId", "none"),
        "standing": state["factionStanding"].get(
            faction_move.get("factionId"), 0),
        "heat": state["clocks"].get("heat", 0),
        "npc": npc_demand.get("npcId", "none"),
        "location": packet.get("location") or ctx["location_id"],
        "events": json.dumps([ctx["event"]] if ctx.get("event") else []),
        "visible_facts": ", ".join(ctx.get("visible_facts") or ["scene as described"]),
        "event_log": json.dumps(state["eventLog"]),
        "component": "runtime event",
    }


def prompt_variables(node, ctx):
    """Public seam for model callers, item 86.

    Same variables the loop renders its own prompts from, so a
    model handler and the execution log hash one identical prompt.
    Hidden facts appear as a count only.
    """
    return _variables(node, ctx)


def _render_prompt(node, ctx):
    if node not in TEMPLATES:
        return None, []
    result = render(node, _variables(node, ctx))
    if not result["ok"]:
        return None, result["missing"]
    return result["prompt"], []


def _propose_event(ctx):
    """Default event proposal from the mechanics outcome."""
    outcome = ctx["check"]["outcome"]
    deltas = []
    if outcome == "failure":
        deltas.append({"kind": "clock", "clock": "heat", "amount": 1,
                       "reason": "public failure draws attention"})
    location = (ctx.get("packet") or {}).get("location") or ctx["location_id"]
    return {"id": f"event.runtime.{ctx['seed']}.{ctx['pass']}",
            "kind": "check", "deltas": deltas,
            "narration": f"{ctx['action']} at {location}: {outcome}.",
            "visibleFactIds": [], "hiddenFactIds": []}


def _repair_event(event, errors, fact_truths, repair_reason):
    """One repair attempt. Fixes leaks and missing reasons only.

    Unknown clocks, unknown delta kinds, and bad fact states are not
    repairable here. They stay rejected rather than being guessed at.
    """
    fixed = copy.deepcopy(event)
    codes = {error["code"] for error in errors}
    if "hidden_leak" in codes:
        narration = fixed.get("narration", "")
        for fact_id in fixed.get("hiddenFactIds", []):
            truth = fact_truths.get(fact_id, "")
            if truth:
                narration = narration.replace(truth, "[withheld]")
        fixed["narration"] = narration
    if "hidden_visible_overlap" in codes:
        hidden = set(fixed.get("hiddenFactIds", []))
        fixed["visibleFactIds"] = [fact_id for fact_id in
                                   fixed.get("visibleFactIds", [])
                                   if fact_id not in hidden]
    if "clock_reason_required" in codes:
        for delta in fixed.get("deltas", []):
            if delta.get("kind") == "clock" and not delta.get("reason"):
                delta["reason"] = repair_reason
    return fixed


def _default_handler(node, ctx):
    if node == "intake":
        return {"locationId": ctx["location_id"], "action": ctx["action"]}
    if node == "contract_check":
        for clock, value in ctx["state"]["clocks"].items():
            if not isinstance(value, int) or not 0 <= value <= 10:
                raise ValueError(f"{clock} clock out of range: {value!r}")
        return {"clocks": dict(ctx["state"]["clocks"])}
    if node == "director":
        ctx["packet"] = direct(ctx["location_id"],
                               heat=ctx["state"]["clocks"].get("heat", 0),
                               toxicity=ctx["state"]["clocks"].get("toxicity", 0),
                               seed=ctx["seed"])
        return {"location": ctx["packet"]["location"],
                "hiddenFactCount": ctx["packet"]["hiddenFactCount"],
                "proposalKinds": [p["kind"] for p in ctx["packet"]["proposals"]]}
    if node == "mechanics":
        ctx["check"] = dice_check(modifier=ctx["modifier"],
                                  difficulty=ctx["difficulty"],
                                  seed=ctx["seed"], label=ctx["action"])
        return {"roll": ctx["check"]["roll"], "margin": ctx["check"]["margin"],
                "outcome": ctx["check"]["outcome"],
                "severity": ctx["check"]["severity"]}
    if node in ("faction", "npc"):
        kind = "faction_move" if node == "faction" else "npc_demand"
        found = [p for p in ctx["packet"]["proposals"] if p["kind"] == kind]
        return {"proposals": len(found),
                "ids": [p.get("factionId") or p.get("npcId") for p in found]}
    if node == "renderer":
        ctx["rendered"] = ctx["event"].get("narration", "")
        return {"chars": len(ctx["rendered"])}
    if node == "summarizer":
        ctx["summary"] = (f"Event {ctx['event']['id']} validated. "
                          f"Heat {ctx['state']['clocks'].get('heat', 0)}, "
                          f"toxicity {ctx['state']['clocks'].get('toxicity', 0)}. "
                          "Next pressure named in director proposals.")
        return {"summary": ctx["summary"]}
    if node == "rubric":
        criteria = {"validated": bool(ctx["validation"]["valid"]),
                    "rendered": bool(ctx.get("rendered")),
                    "checkPresent": bool(ctx.get("check")),
                    "hiddenCountOnly": True}
        score = sum(criteria.values()) / len(criteria)
        return {"criteria": criteria, "score": score,
                "verdict": "accept" if score >= 0.75 else "revise"}
    return {}


def run(location_id="location.red_ledger_countinghouse", seed=7,
        action="negotiate", modifier=5, difficulty=10,
        quest="bribery ledger", state=None, handlers=None,
        event_override=None, fact_truths=None,
        repair_reason="scene pressure stated by director",
        max_steps=MAX_STEPS):
    """Run one scene through the prompt chain graph.

    Returns status, execution log, check, event, validation, rendered
    text, summary, and the campaign state after commit. On rejection
    or revise exhaustion the returned state is the input state,
    unchanged, and nothing renders or commits.
    """
    handlers = handlers or {}
    fact_truths = fact_truths or {}
    ctx = {"location_id": location_id, "seed": seed, "action": action,
           "modifier": modifier, "difficulty": difficulty, "quest": quest,
           "state": copy.deepcopy(state) if state else new_state(),
           "packet": None, "check": None, "event": None,
           "validation": None, "rendered": None, "summary": None,
           "visible_facts": [], "pass": 1}
    log = ExecutionLog()
    repairs = 0
    revises = 0
    status = "committed"

    def step(node, branch=None):
        if len(log.entries) >= max_steps:
            raise _StepLimit(node)
        prompt, missing = _render_prompt(node, ctx)
        if missing:
            log.add(node, "missing_variables", branch,
                    {"missing": missing}, prompt)
            raise _Abort("missing_variables")
        handler = handlers.get(node, _default_handler)
        detail = handler(node, ctx) or {}
        log.add(node, "ok", branch, detail, prompt)
        return detail

    try:
        while True:
            step("intake")
            step("contract_check", "contract_check")
            step("director", "director")
            for node in GRAPH["director"]:
                step(node, node)
            if event_override is not None and ctx["pass"] == 1:
                ctx["event"] = copy.deepcopy(event_override)
            else:
                ctx["event"] = _propose_event(ctx)
            while True:
                prompt, missing = _render_prompt("validator", ctx)
                if len(log.entries) >= max_steps:
                    raise _StepLimit("validator")
                check_state = dict(ctx["state"], factTruths=fact_truths)
                ctx["validation"] = validate(ctx["event"], check_state)
                valid = ctx["validation"]["valid"]
                log.add("validator", "ok" if valid else "rejected",
                        "renderer" if valid else "repair",
                        {"valid": valid,
                         "errorCodes": [e["code"] for e in
                                        ctx["validation"]["errors"]],
                         "firedThresholds": ctx["validation"]["firedThresholds"]},
                        prompt)
                if valid:
                    break
                if repairs >= MAX_REPAIRS:
                    status = "rejected"
                    break
                repairs += 1
                ctx["event"] = _repair_event(ctx["event"],
                                             ctx["validation"]["errors"],
                                             fact_truths, repair_reason)
                if len(log.entries) >= max_steps:
                    raise _StepLimit("repair")
                log.add("repair", "ok", "validator",
                        {"attempt": repairs,
                         "fixedCodes": sorted({e["code"] for e in
                                               ctx["validation"]["errors"]})})
            if status == "rejected":
                break
            step("renderer", "renderer")
            step("summarizer", "summarizer")
            rubric = step("rubric", "rubric")
            if rubric.get("verdict") == "revise":
                if revises >= MAX_REVISES:
                    status = "revise_exhausted"
                    log.add("revise", "exhausted", None, {"revises": revises})
                    break
                revises += 1
                ctx["pass"] += 1
                log.add("revise", "ok", "director", {"revises": revises})
                continue
            new_campaign_state, result = apply_event(
                copy.deepcopy(ctx["state"]), ctx["event"])
            if not result["valid"]:
                status = "rejected"
                log.add("commit", "rejected", None,
                        {"errorCodes": [e["code"] for e in result["errors"]]})
                break
            ctx["state"] = new_campaign_state
            log.add("commit", "ok", "next_scene",
                    {"eventId": ctx["event"]["id"],
                     "clocks": dict(ctx["state"]["clocks"])})
            log.add("next_scene", "ok", None,
                    {"lastEventId": ctx["state"]["lastEventId"]})
            break
    except _StepLimit as limit:
        status = "step_limit"
        log.add(limit.node, "step_limit", None, {"maxSteps": max_steps})
    except _Abort as abort:
        status = abort.status

    return {"status": status, "log": log.entries, "check": ctx["check"],
            "event": ctx["event"], "validation": ctx["validation"],
            "rendered": ctx["rendered"] if status == "committed" else None,
            "summary": ctx["summary"] if status == "committed" else None,
            "state": ctx["state"], "repairs": repairs, "revises": revises}


class _StepLimit(Exception):
    def __init__(self, node):
        self.node = node


class _Abort(Exception):
    def __init__(self, status):
        self.status = status


def main():
    ap = argparse.ArgumentParser(description="Vantarum agent runtime loop")
    ap.add_argument("--location", default="location.red_ledger_countinghouse")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--action", default="negotiate")
    ap.add_argument("--modifier", type=int, default=5)
    ap.add_argument("--difficulty", type=int, default=10)
    ap.add_argument("--quest", default="bribery ledger")
    ap.add_argument("--heat", type=int, default=0)
    ap.add_argument("--toxicity", type=int, default=0)
    ap.add_argument("--event-json", help="proposed event JSON, repair demo")
    ap.add_argument("--log-file", help="write execution log as JSONL")
    args = ap.parse_args()
    state = new_state()
    state["clocks"] = {"heat": args.heat, "toxicity": args.toxicity}
    result = run(location_id=args.location, seed=args.seed,
                 action=args.action, modifier=args.modifier,
                 difficulty=args.difficulty, quest=args.quest, state=state,
                 event_override=json.loads(args.event_json)
                 if args.event_json else None)
    if args.log_file:
        result["logEntriesWritten"] = write_log(args.log_file, result["log"])
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "committed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
