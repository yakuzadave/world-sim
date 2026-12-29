---
id: vantarum.synthesis.release_0_4
type: synthesis
name: Release 0.4 Readiness Review
status: draft
known: true
origin: claude_draft
export:
  voyage: false
  bespoke: true
received: 2026-12-28
tags:
  - vantarum/synthesis
  - vantarum/release
---

# Release 0.4 Readiness Review

Draft bespoke only, origin claude_draft. Readiness review and changelog draft against release 0.3, cut 2026-12-27 at local commit e51b707. Refreshed 2026-12-28 at queue item 109 after Dave promotions and items 100 to 108. The cut stays Dave call. RELEASE.md still reads 0.3 until Dave approves item 107.

## Verdict

Ready to cut on Dave word. No technical blocker after this refresh. The refresh verification found two stale test assertions left by item 108, the clock sweep cell count and the quest branch canvas node and edge counts. Both are fixed in this item and the suite passes in full. Open Dave decisions do not block: two draft quest graphs stay barred from Voyage export, and the terminal effects proposal and clean_win fix are proposals, not shipped behavior.

## Delta since 0.3

50 files changed, 5051 insertions, 35 deletions at item 108 head 95223c9, items 90 to 108 plus promotion and push records. This refresh adds the two stale assertion fixes on top.

- Item 90: quest branch playtest transcript, playtest-quest-branch-45.md, tools/playtest_transcript_two.py. Bribery ledger seed 7 to costly_win, leak repair proven, rubric 2.75. Promoted ready by Dave 2026-12-28 with transcript 42.
- Item 92: PLAN current state refresh post 0.3.
- Item 93: seventh quest branch graph, the_unweighed_ash.json draft bespoke only.
- Item 94: branch route diversity sweep, tools/branch_sweep.py, branch-route-sweep-46.md draft. Finding: clean_win unreachable in forged_debts and privilege_bypass, fix proposal awaiting Dave, quantified next at item 110.
- Item 95: router events into live loop, tools/router_loop.py. All graphs commit at seed 7, zero repairs, final clocks match router.
- Item 96: recorded transport playtest, tools/playtest_recorded_transport.py, playtest-recorded-transport-47.md draft. Narration 2 capped, rubric 2.88, zero external calls.
- Item 97: branch terminal state effects proposal, branch-terminal-effects-48.md draft, tools/terminal_effects.py. Now 24 terminals across eight graphs, dry run 24 of 24 committed, graph files untouched, awaiting Dave approval.
- Item 98: quest branch canvas, Vantarum Quest Branches.canvas, now 49 nodes and 48 edges across eight graphs, zero orphans, tools/make_quest_branches_canvas.py.
- Item 99: first release 0.4 readiness review, superseded by this refresh.
- Item 100: PLAN current state refresh post 0.4 review.
- Item 101: multi quest session chain, tools/quest_chain.py. Clocks, standing, and discovered facts carry across quest boundaries with snapshots asserted.
- Item 102: terminal effects canvas, Vantarum Terminal Effects.canvas, now 88 nodes and 79 edges, zero orphans.
- Item 103: content expansion batch four, five objects. Promoted ready by Dave 2026-12-28. Corpus 203 to 208 ready.
- Item 104: save slot quest state, tools/quest_state.py. Active quest position in campaign state and save slots, validated quest delta, resume mid graph without rerolling, old slots load with null.
- Item 105: human play packet, human-play-packet-50.md draft, tools/human_play_packet.py. Bribery ledger session runnable by hand, hidden facts as count only.
- Item 106: branch sweep armed clock starts, branch-clock-starts-51.md draft. Now 72 cells and 72000 routes across eight graphs, crisis reset share 0 everywhere.
- Item 108: eighth quest branch graph, the_cold_safe_receipt.json draft bespoke only, clean_win reachable at modifier 2 difficulty 12. Phase 11 queue items 108 to 115 assigned, item 107 release cut blocked on Dave approval.

## Verified numbers, 2026-12-28 refresh

- Corpus 208 objects, 208 ready, 0 draft objects, audit 0 errors, 0 warnings, 121 references, 0 gap targets, 18 aliases, boilerplate 0, one-way conflicts 0.
- Schema lint 0 errors. Empty census requirements 1, intentional.
- Suite 231 passing after the two stale assertion fixes, coverage 76 of 76 tools, quality score 100, parser 251 of 251, improvement areas empty.
- Export schema version 2, runtime 208, voyage 208, barred objects 0, questBranches runtime 8 voyage 6 barred 2, the barred graphs named the_cold_safe_receipt and the_unweighed_ash, export_diff ok true, zero leaks, zero drift.
- Route graph 18 locations, 19 routes, total distance 39, isolated zero, unreachable zero.
- World-sim main 595e0a0c64e9a226c0fc0eeb83c37dd6608b083b carries items 99 to 105. Unpushed local increments since that push: item 106, the promotions commit, item 108, and this item 109. Push stays batched under the Dave 2026-12-27 rule, and a promotion push approval from 2026-12-28 is still pending, so no new push request this run.

## Migration notes draft

No schema version change, still version 2. No dependency changes. New tools are additive: branch_sweep, router_loop, playtest_transcript_two, playtest_recorded_transport, terminal_effects, make_quest_branches_canvas, quest_chain, make_terminal_effects_canvas, quest_state, human_play_packet. Save slots gain an additive activeQuest field, old slots load with null, no migration step. Two draft graph files join the runtime bundle and stay barred from Voyage export until Dave promotes them. Rollback: return to the 0.3 snapshot and regenerate exports, export_diff zero drift.

## Open decisions carried, not blockers

- Promote or hold: the Unweighed Ash and Cold Safe Receipt branch graphs, recorded transport transcript 47, human play packet 50, clock starts report 51, branch route sweep 46, terminal effects proposal 48. Asked once each, not re-asked.
- Terminal effects shape and values, clock relief clamp at zero recommended. Asked once at item 97.
- Clean_win fix, modifier 3 or difficulty 12 for forged_debts and privilege_bypass. Asked once at item 94, item 110 quantifies the options.
- Release 0.4 cut itself, item 107. Asked once at item 99, not re-asked.

## Next

Item 110 modifier sensitivity sweep. Release 0.4 cut stays item 107 on Dave approval, RELEASE.md unchanged until then.
