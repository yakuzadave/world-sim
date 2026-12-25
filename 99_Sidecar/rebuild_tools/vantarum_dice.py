#!/usr/bin/env python3
"""Vantarum dice and oracle table tooling.

Built on general dice roller at ~/workspace/tools/dice.py.
Vantarum model: checks and combat 1d20 plus modifier against difficulty,
oracle and encounter tables 1d6, severity ladder 1 cost 2 hard hit 3 severe,
heat and toxicity clocks thresholds 3, 6, 10 reset to 6 at crisis.

CLI:
  vantarum_dice.py check --modifier 5 --difficulty 10 --seed 7 --label "Lie Low"
  vantarum_dice.py save --modifier 3 --seed 7
  vantarum_dice.py oracle path/to/table.md --seed 7
  vantarum_dice.py clock heat 2 --add 1
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "tools"))
from dice import roll  # noqa: E402

CLOCK_THRESHOLDS = {
    "heat": [(3, "Description Taken"), (6, "Warrant Pattern"), (10, "Enclosure Sweep")],
    "toxicity": [(3, "Symptoms Show"), (6, "Impairment Sets In"), (10, "Clinic or Collapse")],
}


def severity_for_margin(margin):
    """Failure margin to severity ladder. Success margin gives advantage steps."""
    if margin >= 10:
        return {"outcome": "strong_success", "severity": 0, "advantage": 2}
    if margin >= 5:
        return {"outcome": "success", "severity": 0, "advantage": 1}
    if margin >= 0:
        return {"outcome": "success", "severity": 0, "advantage": 0}
    if margin >= -4:
        return {"outcome": "failure", "severity": 1, "advantage": 0}
    if margin >= -9:
        return {"outcome": "failure", "severity": 2, "advantage": 0}
    return {"outcome": "failure", "severity": 3, "advantage": 0}


def check(modifier=0, difficulty=10, seed=None, label="check", kind="skill_check"):
    expr = f"1d20+{modifier}" if modifier >= 0 else f"1d20{modifier}"
    r = roll(expr, seed=seed, label=label)
    margin = r.total - difficulty
    result = severity_for_margin(margin)
    return {
        "kind": kind,
        "label": label,
        "formula": expr,
        "roll": r.total,
        "difficulty": difficulty,
        "margin": margin,
        **result,
        "summary": f"{label}: {expr} = {r.total} vs {difficulty}, margin {margin:+d}, {result['outcome']}"
        + (f", severity {result['severity']}" if result["severity"] else "")
        + (f", advantage {result['advantage']}" if result["advantage"] else ""),
    }


def clock_advance(clock, current, add=1):
    if clock not in CLOCK_THRESHOLDS:
        raise ValueError(f"unknown clock {clock}")
    if not 0 <= current <= 10:
        raise ValueError("clock value must be 0 to 10")
    new = min(10, current + add)
    fired = [name for threshold, name in CLOCK_THRESHOLDS[clock] if current < threshold <= new]
    reset = new >= 10
    final = 6 if reset else new
    return {
        "clock": clock,
        "from": current,
        "to": final,
        "fired": fired,
        "reset": reset,
        "summary": f"{clock} {current} to {final}"
        + (f", fired {', '.join(fired)}" if fired else "")
        + (", crisis reset to 6" if reset else ""),
    }


def parse_table_markdown(text):
    """Parse markdown table rows: | 1 | outcome | optional trigger |"""
    rows = {}
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2 or not cells[0].isdigit():
            continue
        rows[int(cells[0])] = {
            "outcome": cells[1],
            "link": cells[2] if len(cells) > 2 else "",
        }
    if not rows:
        raise ValueError("no numeric table rows found")
    return rows


def oracle(path, seed=None, label="oracle"):
    text = Path(path).read_text(encoding="utf-8")
    rows = parse_table_markdown(text)
    sides = max(rows)
    r = roll(f"1d{sides}", seed=seed, label=label)
    entry = rows.get(r.total)
    if entry is None:
        raise ValueError(f"table missing row {r.total}")
    return {
        "kind": "oracle_roll",
        "label": label,
        "formula": f"1d{sides}",
        "roll": r.total,
        "outcome": entry["outcome"],
        "link": entry["link"],
        "summary": f"{label}: 1d{sides} = {r.total}, {entry['outcome']}",
    }


def event_record(result, actor_id="", scene_id=""):
    """Wrap a roll result as event schema proposal record."""
    return {
        "type": "event",
        "kind": result.get("kind", "roll"),
        "actorId": actor_id,
        "sceneId": scene_id,
        "deltas": [],
        "clockChanges": {},
        "factIds": [],
        "validatorStatus": "proposed",
        "repairAttempts": 0,
        "roll": result,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Vantarum dice and oracle tables")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name in ("check", "save"):
        p = sub.add_parser(name)
        p.add_argument("--modifier", type=int, default=0)
        p.add_argument("--difficulty", type=int, default=10)
        p.add_argument("--seed", type=int, default=None)
        p.add_argument("--label", default=name)
        p.add_argument("--json", action="store_true")

    p = sub.add_parser("oracle")
    p.add_argument("path")
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--label", default="oracle")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("clock")
    p.add_argument("clock", choices=sorted(CLOCK_THRESHOLDS))
    p.add_argument("current", type=int)
    p.add_argument("--add", type=int, default=1)
    p.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    if args.cmd in ("check", "save"):
        kind = "skill_check" if args.cmd == "check" else "saving_throw"
        result = check(args.modifier, args.difficulty, args.seed, args.label, kind)
    elif args.cmd == "oracle":
        result = oracle(args.path, args.seed, args.label)
    else:
        result = clock_advance(args.clock, args.current, args.add)

    print(json.dumps(result, indent=2) if getattr(args, "json", False) else result["summary"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
