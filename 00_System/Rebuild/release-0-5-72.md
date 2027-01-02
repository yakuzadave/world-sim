---
id: vantarum.synthesis.release_0_5
type: synthesis
name: Release 0.5 Readiness Review
status: draft
known: true
origin: claude_draft
export:
  voyage: false
  bespoke: true
received: 2027-01-01
tags:
  - vantarum/synthesis
  - vantarum/release
---

# Release 0.5 Readiness Review

Queue item 163, 2027-01-01, refreshed at item 176 on 2027-01-02. Draft bespoke only, origin claude_draft. Readiness verdict and changelog draft against release 0.4, cut 2026-12-31 at local commit 042a8bf. RELEASE.md still reads 0.4 until Dave approves the cut.

## Verdict

Ready to cut on Dave word. No technical blocker. The fifteen draft objects from batches twelve through fourteen, the three draft branch graphs, human play packets eight through ten, and the sweep, chain, and census reports stay export barred or bespoke only, so the open promotion decisions do not block a cut. Terminal effects item 97 stays a proposal behind a preview flag and was not part of the 0.4 promotion approval, effects land nowhere until Dave approves it. The world-sim push is the one open operational line: sixteen increments are unpushed since 9b86574a, the latest attempt this run restarted mid call and the head was verified unchanged, so a cut on Dave word should push first or ride the next batched push.

## Delta since 0.4

52 files changed, 3923 insertions, 125 deletions against local commit 042a8bf, items 156 and 158 to 175 plus push and promotion records. Item 157 was superseded by the 0.4 cut itself. The item 163 review covered items through 162 at 33 files and 1474 insertions, this refresh adds items 163 to 175.

- Item 156: branch sweep armed conditional census, armed-conditional-census-69.md draft and conditional census mode in tools/branch_sweep.py. Fourteen conditionals on fourteen graphs, standing 9 across 7 factions with Bone Dust Reclaimers and Free Coil Union repeating, clock 2, fact 2, resource 1. Armed escalation share tracks failure faces, privilege_bypass the one self armed graph at baseline.
- Items 158, 164, and 171: PLAN current state refreshes, phase 18, 19, and 20 queues assigned.
- Item 159: fifteenth quest branch graph, the_second_soft_glove.json draft bespoke only. Work the stands modifier 2 difficulty 12, clean_win on roll 20 at margin exactly 10, failure heat plus 1, setback conditional on resource stamina at least 2 to escalation, resource conditionals 1 of 14 to 2 of 15.
- Item 160: content expansion batch twelve, five draft objects, skill.prop_the_landing, ability.shore_the_stair, table.brownout_spire_toll, item.landing_harness, quest.the_settling_seals. Corpus 248 objects, 243 ready, 5 draft.
- Item 161: human play packet eight, human-play-packet-eight-70.md draft. Second Soft Glove session runnable by hand, hidden facts as count only, focus on the stamina resource conditional.
- Item 162: standing repeat pair chain, standing-repeat-pair-chain-71.md draft and standing repeat pairs mode in tools/branch_sweep.py. One standing gain routes 9067 escalations over 10000 chains per repeat pair against exact 0.9, double the single graph return of 0.45.
- Item 163: this readiness review, first version.
- Item 165: sixteenth quest branch graph, the_settling_seals.json draft bespoke only. Measure the landings modifier 2 difficulty 12, failure heat plus 1, setback conditional on fact.hollow_support_hab.hidden discovered to escalation, fact conditionals 2 of 15 to 3 of 16. Coverage exception from batch twelve closed at that point, 16 quests and 16 graphs.
- Item 166: content expansion batch thirteen, five draft objects, skill.count_the_tags, ability.read_the_tag_row, table.redmarket_toll, item.bone_tag_pouch, quest.the_stamped_tag_row. Corpus 253 objects, 243 ready, 10 draft.
- Item 167: human play packet nine, human-play-packet-nine-72.md draft. The Settling Seals by hand, focus on the discovered fact conditional.
- Item 168: resource conditional chain sweep, resource-conditional-chain-73.md draft. Focus and stamina gates chained on one carried state, gate is a cliff, both resources route 8591 escalations over 10000 chains against exact 0.85, no repeat discount.
- Item 169: terminal effects census refresh, terminal-effects-census-74.md draft. Proposal recounted across 16 graphs, 48 terminals, 111 proposed effects, dry run 48 of 48, proposal still unapproved.
- Item 172: seventeenth quest branch graph, the_stamped_tag_row.json draft bespoke only. Count the tag row modifier 2 difficulty 12, failure toxicity plus 1, setback conditional on fact.bone_filter_fields.hidden discovered to escalation, fact conditionals 3 of 16 to 4 of 17. Terminal effects proposal extended to 17 graphs, 51 terminals, 118 effects, dry run 51 of 51.
- Item 173: content expansion batch fourteen, five draft objects, skill.hold_the_chit_window, ability.let_the_queue_talk, table.free_coil_wage, item.enclosure_overshoes, quest.the_sealed_writ_box. Corpus 258 objects, 243 ready, 15 draft. The new quest carries the one named graph coverage exception.
- Item 174: human play packet ten, human-play-packet-ten-75.md draft. The Stamped Tag Row by hand, focus on the discovered fact conditional and toxicity on failure.
- Item 175: fact conditional chain sweep, fact-conditional-chain-76.md draft. Four fact gated graphs chained on one carried state, baseline and all suspected both route 0 escalations, suspicion buys nothing, all discovered routes 17040 escalations at 1.704 per chain against exact 1.7.

## Verified numbers, 2027-01-02

- Corpus 258 objects, 243 ready, 15 draft, audit 0 errors, 0 warnings, 140 references, 0 gap targets, 18 aliases, boilerplate 0, one-way conflicts 0.
- Schema lint 0 errors. Empty census requirements 1, intentional.
- Suite 371 passing, coverage 82 of 82 tools, 41 test files, quality score 100, parser 301 of 301, improvement areas empty.
- Export schema version 2, runtime 258, Voyage 243, barred objects 15, questBranches runtime 17, Voyage 14, barred 3, export_diff ok true, zero leaks, zero drift.
- Quest graph coverage 18 quests, 17 graphs, 17 covered, 1 named exception quest.the_sealed_writ_box, 0 uncovered, 0 errors, graph status ready 14 and draft 3.
- Route graph 18 locations, 19 routes, total distance 39, isolated zero, unreachable zero.
- Canvases on disk: quest branches 103 nodes and 102 edges, terminal effects 187 nodes and 169 edges with the proposal labeled draft, quest chain 38 nodes and 39 edges.

## Migration notes

No schema version change, still version 2. No dependency changes. No new tools since 0.4, tools/branch_sweep.py gained conditional census, standing repeat pairs, resource chain, and fact chain modes, tools/terminal_effects.py gained census mode, all additive. Save slot and portable bundle formats unchanged. The fifteen batch drafts and the three draft branch graphs stay barred from Voyage export until Dave promotes them. Rollback: return to the 0.4 snapshot and regenerate exports, export_diff zero drift.

## Open decisions carried

- Release 0.5 cut, Dave word only, queued item 170.
- Promotions: batches twelve through fourteen fifteen objects, the Second Soft Glove, Settling Seals, and Stamped Tag Row graphs, packets eight through ten, and the census, chain, and sweep reports, each asked once at its item, not re-asked.
- Terminal effects shape and values, item 97, clock relief clamp at zero recommended. Preview evidence stands, effects land nowhere until Dave approves.
- The Sealed Writ Box branch graph is not yet built, named quest graph coverage exception.
- Live external model call and human play remain the remaining proof. External transport stays refused until Dave approves, and no hand run has been reported.
- World-sim push open line: sixteen increments unpushed since 9b86574a, attempts keep restarting mid call with the head verified unchanged each time.

## Next

Phase 20 queue items 176 and 177 remain, next item 177 terminal effects preview chain refresh. Release 0.5 cut stays item 170, blocked on Dave word.
