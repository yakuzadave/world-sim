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

Draft bespoke only, origin claude_draft. Readiness review and changelog draft against release 0.3, cut 2026-12-27 at local commit e51b707. Refreshed 2026-12-28 at queue item 109, refreshed again 2026-12-29 at queue item 122 after items 110 to 121 and Dave decisions, refreshed a third time 2026-12-29 at queue item 129 after items 123 to 128 and the batch seven promotion, refreshed a fourth time 2026-12-30 at queue item 136 after items 130 to 135, refreshed a fifth time 2026-12-31 at queue item 143 after items 137 to 142. The cut stays Dave call. RELEASE.md still reads 0.3 until Dave approves item 107.

## Verdict

Ready to cut on Dave word. No technical blocker after this fifth refresh. Verification this run found no stale assertions and no failures: audit, schema lint, route graph, export diff, quest graph coverage, full suite, and quality score all ran live. Open Dave decisions do not block: fifteen draft objects and six draft quest graphs stay barred from Voyage export, and terminal effects stay a proposal behind a preview flag, not shipped behavior. The clean_win fix is closed and now verified: modifier 3 applied 2026-12-29, clean_win 509 of 10000 seeds in both repaired graphs at item 128.

## Delta since 0.3

109 files changed, 12425 insertions, 41 deletions at item 142 head 79685d5, items 90 to 142 plus promotion, decision, and push records. Delta since the item 136 refresh at 168011f: 36 files changed, 1586 insertions, 103 deletions, items 137 to 142 plus the push record for items 127 to 136.

- Item 90: quest branch playtest transcript, playtest-quest-branch-45.md, tools/playtest_transcript_two.py. Bribery ledger seed 7 to costly_win, leak repair proven, rubric 2.75. Promoted ready by Dave 2026-12-28 with transcript 42.
- Item 92: PLAN current state refresh post 0.3.
- Item 93: seventh quest branch graph, the_unweighed_ash.json draft bespoke only.
- Item 94: branch route diversity sweep, tools/branch_sweep.py, branch-route-sweep-46.md draft. Finding: clean_win unreachable in forged_debts and privilege_bypass at modifier 2 difficulty 13.
- Item 95: router events into live loop, tools/router_loop.py. All graphs commit at seed 7, zero repairs, final clocks match router.
- Item 96: recorded transport playtest, tools/playtest_recorded_transport.py, playtest-recorded-transport-47.md draft. Narration 2 capped, rubric 2.88, zero external calls.
- Item 97: branch terminal state effects proposal, branch-terminal-effects-48.md draft, tools/terminal_effects.py. Now 36 terminals across twelve graphs, dry run 36 of 36 committed, graph files untouched, awaiting Dave approval.
- Item 98: quest branch canvas, Vantarum Quest Branches.canvas, now 73 nodes and 72 edges across twelve graphs, zero orphans, tools/make_quest_branches_canvas.py.
- Item 99: first release 0.4 readiness review, superseded by the refreshes.
- Item 100: PLAN current state refresh post 0.4 review.
- Item 101: multi quest session chain, tools/quest_chain.py. Clocks, standing, and discovered facts carry across quest boundaries with snapshots asserted.
- Item 102: terminal effects canvas, Vantarum Terminal Effects.canvas, now 132 nodes and 119 edges, zero orphans.
- Item 103: content expansion batch four, five objects. Promoted ready by Dave 2026-12-28. Corpus 203 to 208 ready.
- Item 104: save slot quest state, tools/quest_state.py. Active quest position in campaign state and save slots, validated quest delta, resume mid graph without rerolling, old slots load with null.
- Item 105: human play packet, human-play-packet-50.md draft, tools/human_play_packet.py. Bribery ledger session runnable by hand, hidden facts as count only.
- Item 106: branch sweep armed clock starts, branch-clock-starts-51.md draft. Now 108 cells and 108000 routes across twelve graphs, crisis reset share 0 everywhere.
- Item 108: eighth quest branch graph, the_cold_safe_receipt.json draft bespoke only, clean_win reachable at modifier 2 difficulty 12.
- Item 109: first readiness refresh post promotions. Two stale test assertions fixed.
- Item 110: modifier sensitivity sweep, modifier-sensitivity-52.md draft. Modifier plus 1 and difficulty minus 1 face identical, each shift point trades one failure face for one strong face. Dave chose modifier 3, applied 2026-12-29 to forged_debts and privilege_bypass, clean_win reachable in both.
- Item 111: content expansion batch five, five objects. Promoted ready by Dave 2026-12-29. Corpus 208 to 213 ready.
- Item 112: quest chain save resume integration, tools/quest_chain_state.py. Chain plan and index in save slots, resume at terminal, next start, and mid second quest without rerolling.
- Item 113: human play packet two, human-play-packet-two-53.md. Cold Safe Receipt packet, promoted ready by Dave 2026-12-29 with batch five.
- Item 114: terminal effects in quest chain behind proposal flag. Preview track beside the committed chain, committed state asserted identical flag on or off, effects land nowhere without Dave approval of item 97.
- Item 115: PLAN current state refresh, phase 12 queue items 116 to 122 assigned.
- Item 116: content expansion batch six, five draft objects, skill.walk_it_off, ability.finish_the_shift, table.brownout_spire_encounter, item.tarred_sump_boots, quest.the_short_ration_verse. Corpus 218 objects, 213 ready, 5 draft, awaiting Dave promotion.
- Item 117: quest chain canvas, Vantarum Quest Chain.canvas, now 33 nodes and 34 edges, zero orphans.
- Item 118: save slot chain summary. Chain plan, index, length, and remaining in slot summaries, space payload validation rejects chain drift.
- Item 119: three quest chain route diversity, three-quest-chain-54.md draft. Baseline privilege escalation 1851 of 10000, every one a chain product after a bribery failure. Standing carry arms forged escalation 4445 against 0 baseline.
- Item 120: terminal effects preview report, terminal-effects-preview-55.md draft, tools/terminal_preview_report.py. Divergence 1 of 3 terminals, preview heat 7 against committed 3, committed chain identical flag on or off.
- Item 121: ninth quest graph, the_mournlight_manifest.json draft bespoke only. Count the notches modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Gravewater Kin standing conditional to escalation.
- Item 123: PLAN current state refresh post phase 12, phase 13 queue items 124 to 129 assigned.
- Item 124: content expansion batch seven, five objects. Promoted ready by Dave 2026-12-29. Corpus 218 to 223 objects, 218 ready, 5 draft batch six remaining.
- Item 125: human play packet three, human-play-packet-three-56.md draft. Mournlight Manifest session runnable by hand, hidden facts as count only.
- Item 126: terminal effects preview diversity sweep, tools/terminal_preview_sweep.py, terminal-preview-sweep-57.md draft. Preview divergence priced over 30000 chains, effects land nowhere without item 97 approval.
- Item 127: quest chain canvas chain summary sync. Canvas labels derive through save_slot_ui.chain_summary, 30 nodes and 31 edges, zero orphans.
- Item 128: branch sweep modifier 3 verification, modifier-3-verification-58.md draft. Clean win reachable at the exact expected share in forged_debts and privilege_bypass, modifier 2 counterfactual still zero.
- Item 130: PLAN current state refresh post phase 13, phase 14 queue items 131 to 136 assigned.
- Item 131: tenth quest graph, the_short_ration_verse.json draft bespoke only. Sing the count modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Chain Choir standing conditional to escalation.
- Item 132: eleventh quest graph, the_hand_that_prayed_twice.json draft bespoke only. Count the prayer modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Sepulcher of Recovered Hands standing conditional to escalation.
- Item 133: content expansion batch eight, five draft objects, skill.hold_the_toll_face, ability.name_the_water_price, table.gravewater_encounter, item.filter_bead_cord, quest.the_wet_confession. Corpus 228 objects, 218 ready, 10 draft, awaiting Dave promotion.
- Item 134: human play packet four, human-play-packet-four-59.md draft. The Hand That Prayed Twice session runnable by hand, hidden facts as count only, draft graph status shown.
- Item 135: quest graph coverage audit, tools/quest_graph_coverage.py, quest-graph-coverage-60.md draft. Twelve quests, eleven graphs, eleven covered, one named exception quest.the_wet_confession, zero uncovered, zero errors, export graph counts checked against graphs on disk.
- Item 137: PLAN current state refresh post phase 14, phase 15 queue items 138 to 143 assigned.
- Item 138: twelfth quest graph, the_wet_confession.json draft bespoke only. Count the slips modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Free Coil Union standing conditional to escalation. Coverage exception from item 135 closed at that point, twelve quests and twelve graphs.
- Item 139: content expansion batch nine, five draft objects, skill.ride_the_counterweight, ability.drop_with_the_load, table.furnace_belt_toll, item.ash_pan_lid, quest.the_ninth_bell_count. Corpus 233 objects, 218 ready, 15 draft, awaiting Dave promotion. The new quest carries the one named graph coverage exception.
- Item 140: human play packet five, human-play-packet-five-61.md draft. Forged Debts session runnable by hand, hidden facts as count only, ready graph status shown, clean win edge at modifier 3 difficulty 13.
- Item 141: branch clean win audit, branch-clean-win-audit-62.md draft. Twelve graphs, exact faces strong 16, success 120, failure 104 of 240, unreachable terminals 0, clean_win routed in baseline and escalation routed when armed in every graph over 10000 seeds each.
- Item 142: save slot export import round trip audit, save-slot-round-trip-audit-63.md draft, tools/save_slot_portable.py. Portable bundle kind vantarum.save_slot schema version 1, import validates before writing and refuses overwrites, five cases equal after round trip, suspected facts count only.

## Verified numbers, 2026-12-31 fifth refresh

- Corpus 233 objects, 218 ready, 15 draft, audit 0 errors, 0 warnings, 130 references, 0 gap targets, 18 aliases, boilerplate 0, one-way conflicts 0.
- Schema lint 0 errors. Empty census requirements 1, intentional.
- Suite 328 passing, coverage 82 of 82 tools, 41 test files, quality score 100, parser 276 of 276, improvement areas empty.
- Export schema version 2, runtime 233, voyage 218, barred objects 15, questBranches runtime 12 voyage 6 barred 6, the barred graphs named the_cold_safe_receipt, the_hand_that_prayed_twice, the_mournlight_manifest, the_short_ration_verse, the_unweighed_ash, and the_wet_confession, export_diff ok true, zero leaks, zero drift.
- Quest graph coverage 13 quests, 12 graphs, 12 covered, 1 named exception quest.the_ninth_bell_count, 0 uncovered, 0 errors, graph status ready 6 and draft 6.
- Route graph 18 locations, 19 routes, total distance 39, isolated zero, unreachable zero.
- World-sim main 01155c59c11052f17dfd756e2a9890bb02e17efe carries items 127 to 136. Unpushed local increments since that push: items 137 to 142 plus this item 143, seven in total. Batched push attempts at items 141 and 142 restarted the service each time and the verified head stayed 01155c59, so the push open line carries and this run pushes the snapshot.

## Migration notes draft

No schema version change, still version 2. No dependency changes. New tools are additive: branch_sweep, router_loop, playtest_transcript_two, playtest_recorded_transport, terminal_effects, make_quest_branches_canvas, quest_chain, make_terminal_effects_canvas, quest_state, human_play_packet, quest_chain_state, make_quest_chain_canvas, terminal_preview_report, terminal_preview_sweep, quest_graph_coverage, save_slot_portable. Save slots gain additive activeQuest and chain fields, old slots load with null, no migration step. Portable save slot bundles are a new additive format at schema version 1, import validates before writing and refuses overwrites by default. Draft objects and draft graph files join the runtime bundle and stay barred from Voyage export until Dave promotes them. The modifier 3 fix changes two graph checks, forged_debts and privilege_bypass, strong success now reachable on the top face. Rollback: return to the 0.3 snapshot and regenerate exports, export_diff zero drift.

## Open decisions carried, not blockers

- Promote or hold: batch six, batch eight, and batch nine fifteen draft objects, the Unweighed Ash, Cold Safe Receipt, Mournlight Manifest, Short Ration Verse, Hand That Prayed Twice, and Wet Confession branch graphs, recorded transport transcript 47, human play packets 50, 56, 59, and 61, and the draft sweep, preview, verification, coverage, clean win, and round trip reports 46, 51, 52, 54, 55, 57, 58, 60, 62, and 63. Asked once each, not re-asked.
- Terminal effects shape and values, clock relief clamp at zero recommended. Asked once at item 97, preview evidence at items 114, 120, and 126.
- Release 0.4 cut itself, item 107. Asked once at item 99, not re-asked.
- Resolved since the first refresh: clean_win modifier 3 fix applied and verified, batch five, batch seven, and packet two promoted, all at Dave word 2026-12-29.

## Next

Phase 15 exhausted except item 107. Phase 16 queue items 144 to 150 assigned in build-queue.md, next item 144 PLAN refresh. Release 0.4 cut stays item 107 on Dave approval, RELEASE.md unchanged until then.
