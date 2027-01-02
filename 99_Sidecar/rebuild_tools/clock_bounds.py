"""Clock bounds rule proposal, queue item 182.

Proposal only. Nothing here changes the validator, the graphs, or
the item 97 terminal effects proposal. It measures what happens
when a proposed terminal clock effect meets a clock near its
floor or cap, under four candidate rules, so Dave can pick one
before terminal effects are adopted.

Facts measured from the code as it stands. Stored clocks run 0
to 9, because campaign_state resets a clock that reaches 10
back to 6 in the same event. The runtime validator accepts a
result of exactly 10 and rejects anything below 0 or above 10
with clock_out_of_range. Branch graph clocks all add 1, so a
branch clock can land on 10 from 9 and never crosses a bound.
Only proposed terminal effects cross: relief of 1 at a clock
of 0, and a surge of 2 at a clock of 9.
"""
import argparse
import collections

from terminal_effects import PROPOSED

STARTS = list(range(10))
THRESHOLDS = (3, 6, 10)
POLICIES = ("reject", "clamp", "drop", "bar")


def clock_effects(proposed=None):
    """Every proposed terminal clock effect, named by terminal."""
    proposed = PROPOSED if proposed is None else proposed
    rows = []
    for graph in sorted(proposed):
        for terminal in sorted(proposed[graph]):
            for effect in proposed[graph][terminal]:
                if effect["kind"] == "clock":
                    rows.append({
                        "graph": graph,
                        "terminal": terminal,
                        "clock": effect["clock"],
                        "amount": effect["amount"],
                        "reason": effect["reason"]})
    return rows


def apply_policy(start, amount, policy):
    """One clock effect at one starting value under one rule.

    Returns the applied amount, the stored value after the
    event, whether the crisis reset fired, thresholds crossed,
    and a status word. A result of exactly 10 stores as 6.
    """
    if policy not in POLICIES:
        raise ValueError(f"unknown policy {policy!r}")
    if not 0 <= start <= 9:
        raise ValueError(f"stored clock start out of range {start}")
    if amount == 0:
        raise ValueError("clock effect amount is never zero")
    raw = start + amount
    status = "applied"
    applied = amount
    if policy == "reject":
        if not 0 <= raw <= 10:
            return {"valid": False, "applied": 0, "stored": start,
                    "crisis": False, "thresholds": [],
                    "status": "rejected"}
    elif policy == "clamp":
        applied = min(max(amount, -start), 10 - start)
        if applied != amount:
            status = "clamped_noop" if applied == 0 else "clamped"
    elif policy == "drop":
        if not 0 <= raw <= 10:
            applied = 0
            status = "dropped"
    elif policy == "bar":
        # Authoring rule: relief is barred and surges are
        # rewritten to at most 1 before they ever reach play.
        if amount < 0:
            applied = 0
            status = "barred"
        elif amount > 1:
            applied = 1
            status = "rewritten"
    after = start + applied
    thresholds = [t for t in THRESHOLDS if start < t <= after]
    crisis = after == 10
    return {"valid": True, "applied": applied,
            "stored": 6 if crisis else after,
            "crisis": crisis, "thresholds": thresholds,
            "status": status}


def summarize(proposed=None):
    """Policy outcomes over every effect and starting value."""
    effects = clock_effects(proposed)
    summary = {}
    for policy in POLICIES:
        counts = collections.Counter()
        for effect in effects:
            for start in STARTS:
                outcome = apply_policy(start, effect["amount"],
                                       policy)
                counts[outcome["status"]] += 1
                counts["crisis"] += outcome["crisis"]
                counts["threshold_crossings"] += len(
                    outcome["thresholds"])
        counts["cells"] = len(effects) * len(STARTS)
        summary[policy] = dict(counts)
    return summary


def risk_rows(proposed=None):
    """Effects that can cross a bound, with the crossing start."""
    rows = []
    for effect in clock_effects(proposed):
        if effect["amount"] < 0:
            rows.append({**effect, "crossing_start": 0,
                         "bound": "floor"})
        elif effect["amount"] > 1:
            rows.append({**effect, "crossing_start": 9,
                         "bound": "cap"})
    return rows


def render_markdown():
    effects = clock_effects()
    summary = summarize()
    risks = risk_rows()
    relief = [r for r in risks if r["bound"] == "floor"]
    surge = [r for r in risks if r["bound"] == "cap"]
    amounts = collections.Counter(
        (e["clock"], e["amount"]) for e in effects)
    lines = [
        "---",
        "id: vantarum.synthesis.clock_bounds_rule_79",
        "type: synthesis",
        "name: Clock Bounds Rule Proposal",
        "status: draft",
        "known: true",
        "origin: claude_draft",
        "received: 2027-01-02",
        "export:",
        "  bespoke: true",
        "  voyage: false",
        "tags:",
        "  - vantarum/synthesis",
        "  - vantarum/proposal",
        "---",
        "",
        "# Clock Bounds Rule Proposal",
        "",
        "Queue item 182. Proposal only, draft bespoke only, "
        "origin claude_draft. This decides nothing on its own: "
        "the item 97 terminal effects stay a proposal, and this "
        "rule would only take effect inside that adoption, at "
        "Dave word.",
        "",
        "## The gap",
        "",
        "Stored heat and toxicity run 0 to 9. A clock that "
        "reaches 10 fires the crisis threshold and resets to 6 "
        "in the same event, per the adopted defaults. The "
        "runtime validator accepts a result of exactly 10 and "
        "rejects anything below 0 or above 10. Branch graph "
        "clocks all add 1, so they land on 10 from 9 at worst "
        "and never cross a bound. Proposed terminal effects "
        "are the only clock deltas that can cross.",
        "",
        f"Proposed terminal clock effects: {len(effects)} "
        f"across {len(PROPOSED)} graphs and "
        f"{sum(len(v) for v in PROPOSED.values())} terminals. "
        "By clock and amount: " + ", ".join(
            f"{clock} {amount:+d} x{count}"
            for (clock, amount), count in sorted(amounts.items()))
        + ".",
        "",
        f"Floor risk: {len(relief)} relief effects of 1, "
        "invalid only at a clock of 0. "
        + "; ".join(
            f"{r['graph']} {r['terminal']} {r['clock']} -1"
            for r in relief) + ".",
        "",
        f"Cap risk: {len(surge)} surge effects of 2, invalid "
        "only at a clock of 9, where 9 plus 2 passes the "
        "crisis point instead of landing on it.",
        "",
        "## Measured outcomes",
        "",
        f"Every effect at every stored starting value 0 to 9: "
        f"{summary['reject']['cells']} cells per rule, counted "
        "by tools/clock_bounds.py.",
        "",
        "| Rule | Rejected | Adjusted | Crisis resets | "
        "Threshold crossings |",
        "| - | - | - | - | - |",
    ]
    adjusted = {
        "reject": 0,
        "clamp": summary["clamp"].get("clamped", 0)
        + summary["clamp"].get("clamped_noop", 0),
        "drop": summary["drop"].get("dropped", 0),
        "bar": summary["bar"].get("barred", 0)
        + summary["bar"].get("rewritten", 0),
    }
    for policy in POLICIES:
        row = summary[policy]
        lines.append(
            f"| {policy} | {row.get('rejected', 0)} | "
            f"{adjusted[policy]} | {row['crisis']} | "
            f"{row['threshold_crossings']} |")
    lines += [
        "",
        "## Options",
        "",
        "A. Clamp at the bound, recommended. Relief at 0 "
        "applies as no clock delta, a surge of 2 at 9 applies "
        "as 1 and lands on 10, so the crisis still fires and "
        "the clock resets to 6. No terminal event ever fails "
        "validation at its last scene, and no proposed effect "
        "value changes. Clamp where the terminal event is "
        "built, in router_loop folding, not in the validator: "
        "agent proposed events stay strictly checked, authored "
        "terminal data gets bounded. The applied amount goes "
        "in the delta, and the clamp is noted in the execution "
        "log so the record shows what was authored and what "
        "landed.",
        "",
        "B. Drop a crossing effect. Relief at 0 and a surge "
        "at 9 both vanish. Simple, but the surge case loses "
        "the crisis the fiction just earned, which is the "
        "worst outcome on the table: the clock sits at 9, the "
        "escalation lands, and nothing fires.",
        "",
        "C. Bar it in authoring. No relief effects, surges "
        "capped at 1 in the data. Nothing crosses at runtime, "
        "but both relief terminals lose their beat and every "
        "surge terminal gets weaker at every starting value, "
        "not just at 9, to fix a one cell problem.",
        "",
        "D. Keep rejecting. The terminal event fails "
        "validation and the quest stalls at its final scene "
        "pending repair. That spends the one repair attempt "
        "on authored data, not on an agent mistake.",
        "",
        "Storing values below 0 or above 10 is not offered: "
        "it breaks the adopted ten segment clock and every "
        "threshold reading built on it.",
        "",
        "## If Dave picks clamp",
        "",
        "Adoption queues with item 97: router_loop bounds "
        "terminal clock deltas when folding them into the "
        "terminal event, tests cover relief at 0, surge at 9, "
        "and surge at 8 landing on crisis unchanged, and the "
        "validator keeps rejecting out of range agent events. "
        "No graph or effect value changes.",
        "",
        "Decision awaiting Dave, asked once: pick A, B, C, "
        "or D, or hold. Picking a rule does not approve the "
        "item 97 terminal effects themselves.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true",
                        help="write clock-bounds-rule-79.md")
    args = parser.parse_args()
    text = render_markdown()
    if args.write:
        with open("clock-bounds-rule-79.md", "w") as handle:
            handle.write(text)
        print("wrote clock-bounds-rule-79.md")
    else:
        print(text)


if __name__ == "__main__":
    main()
