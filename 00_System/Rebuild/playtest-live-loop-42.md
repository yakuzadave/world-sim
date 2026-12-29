---
id: vantarum.synthesis.playtest_live_loop_42
type: synthesis
name: Live Loop Playtest Transcript
status: ready
promoted: 2026-12-28
known: true
origin: claude_draft
received: 2026-12-26
export:
  bespoke: true
  voyage: true
tags:
  - vantarum/synthesis
  - vantarum/playtest
---

# Live Loop Playtest Transcript

Queue item 79, run 2026-12-26. Three scenes through tools/live_loop.py with deterministic handlers, seed 7, at Red Ledger Countinghouse. Scene two proposes narration carrying a hidden fact truth and a heat delta with no reason. The validator rejects, repairs once, and commits the withheld version. The truth string appears nowhere in this file, the execution log, or the committed state. Generator: tools/playtest_transcript.py, which asserts that before returning.

## Scenes

### Scene 1: negotiate

Check 1d20+5 = 16 vs 10, margin +6, success. Event event.runtime.7.1, status committed, repairs 0, clocks heat 0 toxicity 0.

Rendered: negotiate at Red Ledger Countinghouse: success.

### Scene 2: read the ledger

Check 1d20+5 = 13 vs 10, margin +3, success. Event event.live.leak, status committed, repairs 1, clocks heat 1 toxicity 0.

Rendered: Witnesses mutter that [withheld].

### Scene 3: leave by the canal stair

Check 1d20+5 = 20 vs 10, margin +10, strong_success. Event event.runtime.9.1, status committed, repairs 0, clocks heat 1 toxicity 0.

Rendered: leave by the canal stair at Red Ledger Countinghouse: strong_success.

## Evidence

Scenes committed 3 of 3. Repairs 1, revises 0. Execution log 38 entries, sequence contiguous, scene two validator rejected then repair then validator ok. Final clocks heat 1, toxicity 0. Event log event.runtime.7.1, event.live.leak, event.runtime.9.1.

Hidden leak check: truth absent from result, log, state, and this transcript. Rendered scene two carries the withheld marker in place of the truth. The repaired heat delta carries the director reason the proposal omitted.

## Rubric

- committedScenes: 3 of 3
- hiddenLeak: 3 of 3
- validatorRepair: 3 of 3
- clockReason: 3 of 3
- logIntegrity: 3 of 3
- determinism: 3 of 3
- narration: 1 of 3

Average 2.71, accept true, promotion ready true. Narration scores 1 by design. Deterministic handlers render one terse line per scene, which proves the loop, the gate, and the repair, not the prose. A live model caller behind the same handlers is the remaining proof, and this transcript stays draft until Dave promotes it.
