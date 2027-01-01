---
id: vantarum.synthesis.release_0_4
type: synthesis
name: Release 0.4 Changelog
status: ready
promoted: 2026-12-31
known: true
origin: claude_draft
export:
  voyage: true
  bespoke: true
received: 2026-12-28
tags:
  - vantarum/synthesis
  - vantarum/release
---

# Release 0.4 Changelog

Cut 2026-12-31 on Dave approval, with the pending promotions approved the same day. Changelog against release 0.3, cut 2026-12-27 at local commit e51b707. Readiness was refreshed six times, last at item 150 after items 144 to 149, then items 151 to 155 landed and Dave approved the pending promotions and the cut. RELEASE.md reads 0.4.

## Verdict

Cut. Dave approved the pending promotions and the release 0.4 cut on 2026-12-31. Twenty five draft corpus objects from batches six, eight, nine, ten, and eleven, eight draft quest branch graphs, and twenty draft packets, transcript, and reports promoted ready the same day, provenance origin claude_draft kept. Corpus 243 ready and zero draft, quest branches 14 ready, export barred zero. Terminal effects shape and values were not part of that approval: item 97 stays a proposal behind a preview flag, effects land nowhere until Dave approves it. The clean_win fix is closed and verified: modifier 3 applied 2026-12-29, clean_win 509 of 10000 seeds in both repaired graphs at item 128.

## Delta since 0.3

127 files changed, 14672 insertions, 52 deletions at cut against local commit e51b707, items 90 to 155 plus promotion, decision, and push records.

- Item 90: quest branch playtest transcript, playtest-quest-branch-45.md, tools/playtest_transcript_two.py. Bribery ledger seed 7 to costly_win, leak repair proven, rubric 2.75. Promoted ready by Dave 2026-12-28 with transcript 42.
- Item 92: PLAN current state refresh post 0.3.
- Item 93: seventh quest branch graph, the_unweighed_ash.json draft bespoke only.
- Item 94: branch route diversity sweep, tools/branch_sweep.py, branch-route-sweep-46.md draft. Finding: clean_win unreachable in forged_debts and privilege_bypass at modifier 2 difficulty 13.
- Item 95: router events into live loop, tools/router_loop.py. All graphs commit at seed 7, zero repairs, final clocks match router.
- Item 96: recorded transport playtest, tools/playtest_recorded_transport.py, playtest-recorded-transport-47.md draft. Narration 2 capped, rubric 2.88, zero external calls.
- Item 97: branch terminal state effects proposal, branch-terminal-effects-48.md draft, tools/terminal_effects.py. Now 39 terminals across thirteen graphs, dry run 39 of 39 committed, graph files untouched, awaiting Dave approval.
- Item 98: quest branch canvas, Vantarum Quest Branches.canvas, now 79 nodes and 78 edges across thirteen graphs, zero orphans, tools/make_quest_branches_canvas.py.
- Item 99: first release 0.4 readiness review, superseded by the refreshes.
- Item 100: PLAN current state refresh post 0.4 review.
- Item 101: multi quest session chain, tools/quest_chain.py. Clocks, standing, and discovered facts carry across quest boundaries with snapshots asserted.
- Item 102: terminal effects canvas, Vantarum Terminal Effects.canvas, now 143 nodes and 129 edges, zero orphans.
- Item 103: content expansion batch four, five objects. Promoted ready by Dave 2026-12-28. Corpus 203 to 208 ready.
- Item 104: save slot quest state, tools/quest_state.py. Active quest position in campaign state and save slots, validated quest delta, resume mid graph without rerolling, old slots load with null.
- Item 105: human play packet, human-play-packet-50.md draft, tools/human_play_packet.py. Bribery ledger session runnable by hand, hidden facts as count only.
- Item 106: branch sweep armed clock starts, branch-clock-starts-51.md draft. Now 117 cells and 117000 routes across thirteen graphs, crisis reset share 0 everywhere.
- Item 108: eighth quest branch graph, the_cold_safe_receipt.json draft bespoke only, clean_win reachable at modifier 2 difficulty 12.
- Item 109: first readiness refresh post promotions. Two stale test assertions fixed.
- Item 110: modifier sensitivity sweep, modifier-sensitivity-52.md draft. Modifier plus 1 and difficulty minus 1 face identical, each shift point trades one failure face for one strong face. Dave chose modifier 3, applied 2026-12-29 to forged_debts and privilege_bypass, clean_win reachable in both.
- Item 111: content expansion batch five, five objects. Promoted ready by Dave 2026-12-29. Corpus 208 to 213 ready.
- Item 112: quest chain save resume integration, tools/quest_chain_state.py. Chain plan and index in save slots, resume at terminal, next start, and mid second quest without rerolling.
- Item 113: human play packet two, human-play-packet-two-53.md. Cold Safe Receipt packet, promoted ready by Dave 2026-12-29 with batch five.
- Item 114: terminal effects in quest chain behind proposal flag. Preview track beside the committed chain, committed state asserted identical flag on or off, effects land nowhere without Dave approval of item 97.
- Item 115: PLAN current state refresh, phase 12 queue items 116 to 122 assigned.
- Item 116: content expansion batch six, five draft objects, skill.walk_it_off, ability.finish_the_shift, table.brownout_spire_encounter, item.tarred_sump_boots, quest.the_short_ration_verse. Corpus 218 objects, 213 ready, 5 draft, promoted ready by Dave 2026-12-31.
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
- Item 133: content expansion batch eight, five draft objects, skill.hold_the_toll_face, ability.name_the_water_price, table.gravewater_encounter, item.filter_bead_cord, quest.the_wet_confession. Corpus 228 objects, 218 ready, 10 draft, promoted ready by Dave 2026-12-31.
- Item 134: human play packet four, human-play-packet-four-59.md draft. The Hand That Prayed Twice session runnable by hand, hidden facts as count only, draft graph status shown.
- Item 135: quest graph coverage audit, tools/quest_graph_coverage.py, quest-graph-coverage-60.md draft. Twelve quests, eleven graphs, eleven covered, one named exception quest.the_wet_confession, zero uncovered, zero errors, export graph counts checked against graphs on disk.
- Item 137: PLAN current state refresh post phase 14, phase 15 queue items 138 to 143 assigned.
- Item 138: twelfth quest graph, the_wet_confession.json draft bespoke only. Count the slips modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Free Coil Union standing conditional to escalation. Coverage exception from item 135 closed at that point, twelve quests and twelve graphs.
- Item 139: content expansion batch nine, five draft objects, skill.ride_the_counterweight, ability.drop_with_the_load, table.furnace_belt_toll, item.ash_pan_lid, quest.the_ninth_bell_count. Corpus 233 objects, 218 ready, 15 draft, promoted ready by Dave 2026-12-31. The new quest carries the one named graph coverage exception.
- Item 140: human play packet five, human-play-packet-five-61.md draft. Forged Debts session runnable by hand, hidden facts as count only, ready graph status shown, clean win edge at modifier 3 difficulty 13.
- Item 141: branch clean win audit, branch-clean-win-audit-62.md draft. Twelve graphs, exact faces strong 16, success 120, failure 104 of 240, unreachable terminals 0, clean_win routed in baseline and escalation routed when armed in every graph over 10000 seeds each.
- Item 142: save slot export import round trip audit, save-slot-round-trip-audit-63.md draft, tools/save_slot_portable.py. Portable bundle kind vantarum.save_slot schema version 1, import validates before writing and refuses overwrites, five cases equal after round trip, suspected facts count only.
- Item 144: PLAN current state refresh post phase 15, phase 16 queue items 145 to 150 assigned.
- Item 145: thirteenth quest graph, the_ninth_bell_count.json draft bespoke only. Count the bells modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Free Coil Union standing conditional to escalation. Coverage then 13 quests and 13 graphs with zero exceptions.
- Item 146: content expansion batch ten, five draft objects, skill.call_the_queue, ability.pay_in_names, table.sintered_barrens_toll, item.shardwind_veil, quest.the_gate_book_names. Corpus 238 objects, 218 ready, 20 draft, promoted ready by Dave 2026-12-31. The new quest carries the one named graph coverage exception, branch graph queued item 151.
- Item 147: human play packet six, human-play-packet-six-64.md draft. Furnace Negligence session runnable by hand, hidden facts as count only, toxicity clock conditional and toxicity on failure.
- Item 148: save slot portable CLI audit, save-slot-portable-cli-audit-65.md draft. Export overwrite refusal, usage conflicts exit 2, filesystem failures one JSON error line exit 1, validation errors name field path and message only so suspected fact IDs never reach stdout. Bundle format unchanged.
- Item 149: four quest chain route diversity, four-quest-chain-66.md draft, chain four mode in tools/branch_sweep.py. Toxicity priced as a second carried clock over 10000 seeds, furnace escalation 0 at baseline and 3997 at carried toxicity 2.
- Item 150: release 0.4 readiness refresh six, delta and counts brought current after items 144 to 149.
- Item 151: fourteenth quest graph, the_gate_book_names.json. Vouch the queue modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, Bone Dust Reclaimers standing conditional to escalation. Coverage then 14 quests and 14 graphs with zero exceptions.
- Item 152: PLAN current state refresh post phase 16, phase 17 queue items 153 to 157 assigned.
- Item 153: content expansion batch eleven, five objects, skill.cut_the_cable, ability.shoot_the_counterweight, table.spireline_toll, item.switch_stand_mirror, quest.the_second_soft_glove. Corpus 243 objects. The new quest carries the one named graph coverage exception, branch graph not yet built.
- Item 154: human play packet seven, human-play-packet-seven-67.md. Gate Book Names session runnable by hand, hidden facts as count only.
- Item 155: five quest chain route diversity, five-quest-chain-68.md, chain five mode in tools/branch_sweep.py. Managed Water resource gate priced, combinations of 243 baseline 34 and all armed 220.
- Promotions and cut, 2026-12-31 Dave approved: batches six, eight, nine, ten, and eleven twenty five objects, eight quest branch graphs, human play packets 50, 56, 59, 61, 64, and 67, recorded transport transcript 47, and reports 46, 51, 52, 54, 55, 57, 58, 60, 62, 63, 65, 66, and 68 promoted ready. Item 107 release 0.4 cut executed, RELEASE.md 0.4.

## Verified numbers, 2026-12-31 cut

- Corpus 243 objects, 243 ready, 0 draft, audit 0 errors, 0 warnings, 134 references, 0 gap targets, 18 aliases, boilerplate 0, one-way conflicts 0.
- Schema lint 0 errors. Empty census requirements 1, intentional.
- Suite 346 passing, coverage 82 of 82 tools, 41 test files, quality score 100, parser 286 of 286, improvement areas empty.
- Export schema version 2, runtime 243, voyage 243, barred objects 0, questBranches runtime 14 voyage 14 barred 0, export_diff ok true, zero leaks, zero drift.
- Quest graph coverage 15 quests, 14 graphs, 14 covered, 1 named exception quest.the_second_soft_glove, 0 uncovered, 0 errors, graph status ready 14.
- Route graph 18 locations, 19 routes, total distance 39, isolated zero, unreachable zero.
- Canvases regenerated at cut: quest branches 85 nodes and 84 edges, terminal effects 154 nodes and 139 edges with proposal labeled draft, quest chain 35 nodes and 36 edges, zero orphans each.

## Migration notes

No schema version change, still version 2. No dependency changes. New tools are additive: branch_sweep, router_loop, playtest_transcript_two, playtest_recorded_transport, terminal_effects, make_quest_branches_canvas, quest_chain, make_terminal_effects_canvas, quest_state, human_play_packet, quest_chain_state, make_quest_chain_canvas, terminal_preview_report, terminal_preview_sweep, quest_graph_coverage, save_slot_portable. Save slots gain additive activeQuest and chain fields, old slots load with null, no migration step. Portable save slot bundles are a new additive format at schema version 1, import validates before writing and refuses overwrites by default, and the item 148 CLI audit adds audit, export, and import subcommands with overwrite refusal on export and validation errors that never echo bundle values. All draft objects and draft graph files pending at cut were promoted by Dave and join both bundles. Future drafts stay barred from Voyage export until Dave promotes them. The modifier 3 fix changes two graph checks, forged_debts and privilege_bypass, strong success now reachable on the top face. Rollback: return to the 0.3 snapshot and regenerate exports, export_diff zero drift.

## Open decisions carried

- Terminal effects shape and values, item 97, clock relief clamp at zero recommended. Not part of the 2026-12-31 promotion approval, flagged plainly rather than assumed. Preview evidence at items 114, 120, and 126, effects land nowhere until Dave approves.
- The Second Soft Glove branch graph is not yet built, named quest graph coverage exception.
- Live external model call and human play remain the remaining proof. External transport stays refused until Dave approves, and no hand run has been reported.

## Next

Item 156, branch sweep armed conditional census, already queued in build-queue.md. Item 157 readiness refresh seven is superseded by this cut.
