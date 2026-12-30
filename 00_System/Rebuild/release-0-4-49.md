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

Draft bespoke only, origin claude_draft. Readiness review and changelog draft against release 0.3, cut 2026-12-27 at local commit e51b707. Refreshed 2026-12-28 at queue item 109, refreshed again 2026-12-29 at queue item 122 after items 110 to 121 and Dave decisions. The cut stays Dave call. RELEASE.md still reads 0.3 until Dave approves item 107.

## Verdict

Ready to cut on Dave word. No technical blocker after this second refresh. Verification this run found no stale assertions and no failures. Open Dave decisions do not block: five draft objects and three draft quest graphs stay barred from Voyage export, and terminal effects stay a proposal behind a preview flag, not shipped behavior. The clean_win fix is no longer open. Dave approved modifier 3 and it was applied 2026-12-29.

## Delta since 0.3

77 files changed, 8460 insertions, 40 deletions at item 121 head f8518ba, items 90 to 121 plus promotion, decision, and push records. Delta since the item 109 refresh at 67d99d7: 53 files changed, 3531 insertions, 137 deletions.

- Item 90: quest branch playtest transcript, playtest-quest-branch-45.md, tools/playtest_transcript_two.py. Bribery ledger seed 7 to costly_win, leak repair proven, rubric 2.75. Promoted ready by Dave 2026-12-28 with transcript 42.
- Item 92: PLAN current state refresh post 0.3.
- Item 93: seventh quest branch graph, the_unweighed_ash.json draft bespoke only.
- Item 94: branch route diversity sweep, tools/branch_sweep.py, branch-route-sweep-46.md draft. Finding: clean_win unreachable in forged_debts and privilege_bypass at modifier 2 difficulty 13.
- Item 95: router events into live loop, tools/router_loop.py. All graphs commit at seed 7, zero repairs, final clocks match router.
- Item 96: recorded transport playtest, tools/playtest_recorded_transport.py, playtest-recorded-transport-47.md draft. Narration 2 capped, rubric 2.88, zero external calls.
- Item 97: branch terminal state effects proposal, branch-terminal-effects-48.md draft, tools/terminal_effects.py. Now 27 terminals across nine graphs, dry run 27 of 27 committed, graph files untouched, awaiting Dave approval.
- Item 98: quest branch canvas, Vantarum Quest Branches.canvas, now 55 nodes and 54 edges across nine graphs, zero orphans, tools/make_quest_branches_canvas.py.
- Item 99: first release 0.4 readiness review, superseded by the refreshes.
- Item 100: PLAN current state refresh post 0.4 review.
- Item 101: multi quest session chain, tools/quest_chain.py. Clocks, standing, and discovered facts carry across quest boundaries with snapshots asserted.
- Item 102: terminal effects canvas, Vantarum Terminal Effects.canvas, now 99 nodes and 89 edges, zero orphans.
- Item 103: content expansion batch four, five objects. Promoted ready by Dave 2026-12-28. Corpus 203 to 208 ready.
- Item 104: save slot quest state, tools/quest_state.py. Active quest position in campaign state and save slots, validated quest delta, resume mid graph without rerolling, old slots load with null.
- Item 105: human play packet, human-play-packet-50.md draft, tools/human_play_packet.py. Bribery ledger session runnable by hand, hidden facts as count only.
- Item 106: branch sweep armed clock starts, branch-clock-starts-51.md draft. Now 81 cells and 81000 routes across nine graphs, crisis reset share 0 everywhere.
- Item 108: eighth quest branch graph, the_cold_safe_receipt.json draft bespoke only, clean_win reachable at modifier 2 difficulty 12.
- Item 109: first readiness refresh post promotions. Two stale test assertions fixed.
- Item 110: modifier sensitivity sweep, modifier-sensitivity-52.md draft. Modifier plus 1 and difficulty minus 1 face identical, each shift point trades one failure face for one strong face. Dave chose modifier 3, applied 2026-12-29 to forged_debts and privilege_bypass, clean_win reachable in both.
- Item 111: content expansion batch five, five objects. Promoted ready by Dave 2026-12-29. Corpus 208 to 213 ready.
- Item 112: quest chain save resume integration, tools/quest_chain_state.py. Chain plan and index in save slots, resume at terminal, next start, and mid second quest without rerolling.
- Item 113: human play packet two, human-play-packet-two-53.md. Cold Safe Receipt packet, promoted ready by Dave 2026-12-29 with batch five.
- Item 114: terminal effects in quest chain behind proposal flag. Preview track beside the committed chain, committed state asserted identical flag on or off, effects land nowhere without Dave approval of item 97.
- Item 115: PLAN current state refresh, phase 12 queue items 116 to 122 assigned.
- Item 116: content expansion batch six, five draft objects, skill.walk_it_off, ability.finish_the_shift, table.brownout_spire_encounter, item.tarred_sump_boots, quest.the_short_ration_verse. Corpus 218 objects, 213 ready, 5 draft, awaiting Dave promotion.
- Item 117: quest chain canvas, Vantarum Quest Chain.canvas, now 30 nodes and 31 edges, zero orphans.
- Item 118: save slot chain summary. Chain plan, index, length, and remaining in slot summaries, space payload validation rejects chain drift.
- Item 119: three quest chain route diversity, three-quest-chain-54.md draft. Baseline privilege escalation 1851 of 10000, every one a chain product after a bribery failure. Standing carry arms forged escalation 4445 against 0 baseline.
- Item 120: terminal effects preview report, terminal-effects-preview-55.md draft, tools/terminal_preview_report.py. Divergence 1 of 3 terminals, preview heat 7 against committed 3, committed chain identical flag on or off.
- Item 121: ninth quest graph, the_mournlight_manifest.json draft bespoke only. Count the notches modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Gravewater Kin standing conditional to escalation.

## Verified numbers, 2026-12-29 second refresh

- Corpus 218 objects, 213 ready, 5 draft, audit 0 errors, 0 warnings, 124 references, 0 gap targets, 18 aliases, boilerplate 0, one-way conflicts 0.
- Schema lint 0 errors. Empty census requirements 1, intentional.
- Suite 288 passing, coverage 79 of 79 tools, 38 test files, quality score 100, parser 261 of 261, improvement areas empty.
- Export schema version 2, runtime 218, voyage 213, barred objects 5, questBranches runtime 9 voyage 6 barred 3, the barred graphs named the_cold_safe_receipt, the_mournlight_manifest, and the_unweighed_ash, export_diff ok true, zero leaks, zero drift.
- Route graph 18 locations, 19 routes, total distance 39, isolated zero, unreachable zero.
- World-sim main 12a62cce3c59cb516bfcaff40ed71401574efbb7 carries Dave decisions and items 117 to 120. Unpushed local increments since that push: item 121 and this item 122. Push stays batched under the Dave 2026-12-27 rule, below the six increment threshold, so no push request this run.

## Migration notes draft

No schema version change, still version 2. No dependency changes. New tools are additive: branch_sweep, router_loop, playtest_transcript_two, playtest_recorded_transport, terminal_effects, make_quest_branches_canvas, quest_chain, make_terminal_effects_canvas, quest_state, human_play_packet, quest_chain_state, make_quest_chain_canvas, terminal_preview_report. Save slots gain additive activeQuest and chain fields, old slots load with null, no migration step. Draft objects and draft graph files join the runtime bundle and stay barred from Voyage export until Dave promotes them. The modifier 3 fix changes two graph checks, forged_debts and privilege_bypass, strong success now reachable on the top face. Rollback: return to the 0.3 snapshot and regenerate exports, export_diff zero drift.

## Open decisions carried, not blockers

- Promote or hold: batch six five draft objects, the Unweighed Ash, Cold Safe Receipt, and Mournlight Manifest branch graphs, recorded transport transcript 47, human play packet 50, and the draft sweep and preview reports 46, 51, 52, 54, and 55. Asked once each, not re-asked.
- Terminal effects shape and values, clock relief clamp at zero recommended. Asked once at item 97, preview evidence at items 114 and 120.
- Release 0.4 cut itself, item 107. Asked once at item 99, not re-asked.
- Resolved since the first refresh: clean_win modifier 3 fix applied, batch five and packet two promoted, all at Dave word 2026-12-29.

## Next

Phase 12 exhausted except item 107. Phase 13 queue items 123 to 129 assigned in build-queue.md, next item 123 PLAN refresh. Release 0.4 cut stays item 107 on Dave approval, RELEASE.md unchanged until then.
