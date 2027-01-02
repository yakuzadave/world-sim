---
id: vantarum.synthesis.clock_bounds_rule_79
type: synthesis
name: Clock Bounds Rule Proposal
status: draft
known: true
origin: claude_draft
received: 2027-01-02
export:
  bespoke: true
  voyage: false
tags:
  - vantarum/synthesis
  - vantarum/proposal
---

# Clock Bounds Rule Proposal

Queue item 182. Proposal only, draft bespoke only, origin claude_draft. This decides nothing on its own: the item 97 terminal effects stay a proposal, and this rule would only take effect inside that adoption, at Dave word.

## The gap

Stored heat and toxicity run 0 to 9. A clock that reaches 10 fires the crisis threshold and resets to 6 in the same event, per the adopted defaults. The runtime validator accepts a result of exactly 10 and rejects anything below 0 or above 10. Branch graph clocks all add 1, so they land on 10 from 9 at worst and never cross a bound. Proposed terminal effects are the only clock deltas that can cross.

Proposed terminal clock effects: 23 across 18 graphs and 54 terminals. By clock and amount: heat -1 x2, heat +1 x6, heat +2 x12, toxicity +1 x2, toxicity +2 x1.

Floor risk: 2 relief effects of 1, invalid only at a clock of 0. forged_debts escalation heat -1; privilege_bypass clean_win heat -1.

Cap risk: 13 surge effects of 2, invalid only at a clock of 9, where 9 plus 2 passes the crisis point instead of landing on it.

## Measured outcomes

Every effect at every stored starting value 0 to 9: 230 cells per rule, counted by tools/clock_bounds.py.

| Rule | Rejected | Adjusted | Crisis resets | Threshold crossings |
| - | - | - | - | - |
| reject | 15 | 0 | 21 | 89 |
| clamp | 0 | 15 | 34 | 102 |
| drop | 0 | 15 | 21 | 89 |
| bar | 0 | 150 | 21 | 63 |

## Options

A. Clamp at the bound, recommended. Relief at 0 applies as no clock delta, a surge of 2 at 9 applies as 1 and lands on 10, so the crisis still fires and the clock resets to 6. No terminal event ever fails validation at its last scene, and no proposed effect value changes. Clamp where the terminal event is built, in router_loop folding, not in the validator: agent proposed events stay strictly checked, authored terminal data gets bounded. The applied amount goes in the delta, and the clamp is noted in the execution log so the record shows what was authored and what landed.

B. Drop a crossing effect. Relief at 0 and a surge at 9 both vanish. Simple, but the surge case loses the crisis the fiction just earned, which is the worst outcome on the table: the clock sits at 9, the escalation lands, and nothing fires.

C. Bar it in authoring. No relief effects, surges capped at 1 in the data. Nothing crosses at runtime, but both relief terminals lose their beat and every surge terminal gets weaker at every starting value, not just at 9, to fix a one cell problem.

D. Keep rejecting. The terminal event fails validation and the quest stalls at its final scene pending repair. That spends the one repair attempt on authored data, not on an agent mistake.

Storing values below 0 or above 10 is not offered: it breaks the adopted ten segment clock and every threshold reading built on it.

## If Dave picks clamp

Adoption queues with item 97: router_loop bounds terminal clock deltas when folding them into the terminal event, tests cover relief at 0, surge at 9, and surge at 8 landing on crisis unchanged, and the validator keeps rejecting out of range agent events. No graph or effect value changes.

Decision awaiting Dave, asked once: pick A, B, C, or D, or hold. Picking a rule does not approve the item 97 terminal effects themselves.
