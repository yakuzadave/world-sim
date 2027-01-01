---
export:
  bespoke: true
  voyage: true
id: vantarum.synthesis.playtest_recorded_transport_47
known: true
name: Recorded Transport Playtest Transcript
origin: claude_draft
promoted: '2026-12-31'
received: 2026-12-27
status: ready
tags:
- vantarum/synthesis
- vantarum/playtest
type: synthesis
---

# Recorded Transport Playtest Transcript

Queue item 96, run 2026-12-27. Three seed 7 scenes through tools/live_loop.py with the model caller prose handlers, renderer and summarizer, backed by RecordedFakeTransport from tools/model_caller.py. Director, faction, and NPC nodes stay deterministic so the scene packet is real. Mechanics, validator, and commit stay deterministic Python. No external call ran: the transport replays recorded replies, and an external caller without Dave approval is asserted to refuse. Generator: tools/playtest_recorded_transport.py, which asserts the hidden truth appears in no prompt, log, state, or line of this file.

## Scenes

### Scene 1: negotiate the toll receipt

Check 1d20+5 = 16 vs 10, margin +6, success. Event event.runtime.7.1, status committed, repairs 0, clocks heat 0 toxicity 0.

Rendered: The countinghouse clerk weighs the receipt twice before stamping it, and the queue behind you pays for the pause in muttered tolls and shifted baskets.

Summary: Receipt stamped after a public recount. The queue saw the pause, and the desk knows your face now.

### Scene 2: press the ledger clerk on the missing column

Check 1d20+5 = 13 vs 10, margin +3, success. Event event.runtime.8.1, status committed, repairs 0, clocks heat 0 toxicity 0.

Rendered: You press the ledger flat and name the missing column. The clerk answers with a smaller fee and a longer wait, which is how this desk charges for being caught.

Summary: Missing column named, fee reduced, wait lengthened. The clerk kept the last word and the ledger.

### Scene 3: leave by the canal stair

Check 1d20+5 = 20 vs 10, margin +10, strong_success. Event event.runtime.9.1, status committed, repairs 0, clocks heat 0 toxicity 0.

Rendered: The canal stair is wet and unlit. You leave with the marked receipt folded into your cuff, owing the desk a favour it will remember longer than you will.

Summary: Left by the canal stair with the marked receipt. A favour is owed at the countinghouse desk.

## Evidence

Scenes committed 3 of 3. Repairs 0, revises 0. Execution log 36 entries, sequence contiguous, identical on a repeat run with a fresh recorded transport. Model calls 6, three renderer and three summarizer, ledger carrying node, model, and prompt hash only. Final clocks heat 0, toxicity 0. Event log event.runtime.7.1, event.runtime.8.1, event.runtime.9.1.

Guard probes: a recorded reply carrying the hidden truth was rejected by the inbound guard before anything returned, and an external caller constructed without approval refused before any transport ran. External calls this run: 0. The truth string appears nowhere in the prompts the transport recorded, the result, the log, the committed state, or this transcript.

## Rubric

- committedScenes: 3 of 3
- recordedProseUsed: 3 of 3
- hiddenLeak: 3 of 3
- guardProbes: 3 of 3
- callLedger: 3 of 3
- logIntegrity: 3 of 3
- determinism: 3 of 3
- narration: 2 of 3

Average 2.88, accept true, promotion ready true. Narration rescores from 1 to 2: the recorded prose is distinct per scene, substantial, and names a concrete pressure or cost in every render, with nothing withheld. It caps at 2 by design. A recorded fixture proves the handler seam, the guards, and the commit path under prose handlers, not a live model writing under pressure. That proof still needs Dave approval for an external call. This transcript stays draft bespoke only until Dave promotes it.
