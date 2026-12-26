---
id: vantarum.synthesis.promotion_packet_43
type: synthesis
name: Draft Promotion Packet Refresh
status: draft
known: true
origin: claude_draft
received: 2026-12-26
export:
  bespoke: true
  voyage: false
tags:
  - vantarum/synthesis
  - vantarum/promotion
---

# Draft Promotion Packet Refresh

Queue item 82, run 2026-12-26. One packet for the eleven remaining draft artifacts: five batch two corpus objects from item 72 and six quest branch graphs from item 63, which is queue item 71 blocked on Dave. Nothing here is promoted. Drafts stay draft, bespoke only, origin claude_draft, until Dave picks an option below. This packet is the one ask; it is not repeated hourly.

Verified state at packet time: corpus 198 objects, 193 ready, 5 draft, zero errors, zero warnings, 116 references resolved, 18 aliases, zero gap targets, empty census requirements 1 intentional. Export schema version 1, runtime 198, voyage 193, barred 5, zero leaks, zero drift.

## Group one, five batch two corpus drafts

| ID | Name | Type | Rubric | Accept | Promotion ready |
| - | - | - | - | - | - |
| item.toll_receipt_book | Toll Receipt Book | item | 2.8 | true | true |
| item.ash_sieve_gloves | Ash Sieve Gloves | item | 2.8 | true | true |
| item.canal_hook | Canal Hook | item | 2.8 | true | true |
| ability.count_the_tolls | Count the Tolls | ability | 2.8 | true | true |
| ability.work_the_sluice | Work the Sluice | ability | 2.8 | true | true |

Rubric detail, identical for all five: schema 3, naming 3, body 2, exportFlags 3, provenance 3, average 2.8. Body 2 is the only sub max score; each note is short by design, one effect or one bonus with a stated cost. Each carries a faction link where it fits, a cost of ownership or a scene cost, and no hidden facts, so promotion leaks nothing.

Promotion mechanics verified by dry run, all five found, none missing, none already ready:

```text
.venv/bin/python tools/promote.py --dry-run item.toll_receipt_book item.ash_sieve_gloves item.canal_hook ability.count_the_tolls ability.work_the_sluice
```

Export impact if all five promote: corpus stays 198 objects, ready 193 to 198, draft 5 to 0. Runtime bundle stays 198. Voyage export 193 to 198, barred 5 to 0. Schema version stays 1; generated counts byStatus change and export_diff verifies the new stamp. Provenance origin claude_draft is kept, promoted date is stamped, export voyage and bespoke both true.

## Group two, six quest branch graphs

Files in corpus/06_Campaigns/QuestBranches, one JSON graph per quest. Each graph: status draft, origin claude_draft, export bespoke true and voyage false, five nodes, one check node with strong success, success, and failure branches, one setback node with a conditional branch, three terminal texts. Validation zero errors across all six. Seed 7 routing lands every graph on costly_win, so the success path is exercised and the clean win and escalation terminals are validated structurally but not routed by that seed.

| Graph file | Quest ID | Quest status | Quest rubric | Start node | Conditional kind |
| - | - | - | - | - | - |
| bribery_ledger.json | quest.bribery_ledger | ready | 2.8 | locker_swap | fact_discovered |
| forged_debts.json | quest.forged_debts | ready | 2.8 | audit_forgery | standing_at_least |
| furnace_negligence.json | quest.furnace_negligence | ready | 2.8 | copy_pressure_map | clock_at_least |
| managed_water.json | quest.managed_water | ready | 2.8 | trade_kin_names | resource_at_least |
| privilege_bypass.json | quest.privilege_bypass | ready | 2.8 | walk_service_crawl | clock_at_least |
| succession_voices.json | quest.succession_voices | ready | 2.8 | compare_voice_seal | fact_discovered |

Two blockers make graph promotion different from group one, found while preparing this packet:

1. The validator hard requires draft status. tools/quest_branches.py validate_graph errors on any graph whose status is not draft, with the message that branch graphs stay draft claude_draft until promoted. Flipping status to ready today breaks validation and the test suite until that check learns the promoted state.
2. The promote tool does not reach them. tools/promote.py scans corpus markdown only, so the JSON graphs need their own promotion path. The export compiler also ignores the branch JSON today: graphs are in neither the runtime bundle nor the Voyage export, so promoting them changes no export count until an export decision is made.

So graph promotion is a small tooling item first, then a status flip: validator accepts ready with a promoted date, promote path covers JSON, and Dave decides whether ready graphs enter the runtime bundle, the Voyage export, both, or stay bespoke files. Corpus object count does not change either way, since graphs sit outside the 198.

## Options for Dave

- Option A, recommended. Promote the five group one drafts now with the verified command. Graphs stay draft; a follow up queue item does the validator, promote path, and export decision, then graphs promote cleanly. Result: corpus 198 ready, 0 draft, voyage export 198, barred 0.
- Option B. Promote all eleven. Group one flips immediately as in option A, and the graph tooling item is queued next ahead of release 0.3 readiness, with graphs flipping in that run. Result: same corpus and export numbers as option A, plus six ready graphs once tooling lands.
- Option C. Hold everything. Five drafts and six graphs stay draft bespoke only, voyage export stays 193, barred stays 5. No queue change; packet stands as the record and the ask is not repeated.
- Option D. Promote a named subset. Name IDs or graph files; the rest stay draft under the same rules.

The item 79 live loop transcript is also draft bespoke only. It is a synthesis record, not a corpus object or a graph, so it is outside this packet and outside the export counts. It can ride along with any option if Dave says so.

## What happens after a pick

The next hourly run executes the pick, reruns audit, export, and export_diff, updates index and queue, syncs the Build Queue space, and pushes world-sim main with the new SHA. Item 71 closes when the graphs promote or when Dave picks hold. Item 83, release 0.3 readiness review, is next either way unless option B inserts the graph tooling item ahead of it.
