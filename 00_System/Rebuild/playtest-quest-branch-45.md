---
id: vantarum.synthesis.playtest_quest_branch_45
type: synthesis
name: Quest Branch Playtest Transcript
status: ready
promoted: 2026-12-28
known: true
origin: claude_draft
received: 2026-12-27
export:
  bespoke: true
  voyage: true
tags:
  - vantarum/synthesis
  - vantarum/playtest
---

# Quest Branch Playtest Transcript

Queue item 90, run 2026-12-27. The bribery ledger branch graph routed at seed 7 through tools/story_router.py, then the routed path played as three scenes through tools/live_loop.py with deterministic handlers. The router proposes, the loop validates and commits. Scene two plays the terminal cost and proposes narration carrying a hidden fact truth plus a heat delta with no reason. The validator rejects, repairs once, and commits the withheld version. The truth string appears nowhere in this file, the execution log, or the committed state. Generator: tools/playtest_transcript_two.py, which asserts that before returning.

## Branch route

- locker_swap, success, roll 14, margin +2, next costly_win.
- costly_win, terminal. Locker swapped, but a checkpoint clerk keeps a description and a toll receipt with your mark.

Final node costly_win. Router proposed 1 event, validator status proposed. Nothing from the router commits on its own. The scenes below are the commit path.

## Scenes

### Scene 1: swap locker contents during toll dispute

Check 1d20+3 = 14 vs 12, margin +2, success. Event event.runtime.7.1, status committed, repairs 0, clocks heat 0 toxicity 0.

Rendered: swap locker contents during toll dispute at Red Ledger Countinghouse: success.

### Scene 2: face the checkpoint clerk

Check 1d20+5 = 13 vs 10, margin +3, success. Event event.branch.leak, status committed, repairs 1, clocks heat 1 toxicity 0.

Rendered: The clerk smiles like [withheld].

### Scene 3: leave the toll queue with the receipt marked

Check 1d20+5 = 20 vs 10, margin +10, strong_success. Event event.runtime.9.1, status committed, repairs 0, clocks heat 1 toxicity 0.

Rendered: leave the toll queue with the receipt marked at Red Ledger Countinghouse: strong_success.

## Evidence

Branch terminal costly_win reached by the seed route, not picked by hand. Scenes committed 3 of 3. Repairs 1, revises 0. Execution log 38 entries, sequence contiguous, scene two validator rejected then repair then validator ok. Final clocks heat 1, toxicity 0. Event log event.runtime.7.1, event.branch.leak, event.runtime.9.1.

Hidden leak check: truth absent from route, result, log, state, and this transcript. Rendered scene two carries the withheld marker in place of the truth. The repaired heat delta carries the director reason the proposal omitted, so the costly win cost lands as a validated clock change, not as narration alone.

## Rubric

- branchRoute: 3 of 3
- committedScenes: 3 of 3
- hiddenLeak: 3 of 3
- validatorRepair: 3 of 3
- clockReason: 3 of 3
- logIntegrity: 3 of 3
- determinism: 3 of 3
- narration: 1 of 3

Average 2.75, accept true, promotion ready true. Narration scores 1 by design. Deterministic handlers prove the branch route, the gate, and the repair, not the prose. The model caller adapter from item 86 can carry prose behind the same handlers, but no external call runs without Dave approval. This transcript stays draft bespoke only until Dave promotes it.
