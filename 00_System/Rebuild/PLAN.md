---
id: vantarum.plan
type: plan
name: Vantarum Story Engine Plan and Tasks
status: ready
known: true
updated: 2026-12-31
tags:
  - vantarum/plan
  - vantarum/story-engine
---

# Vantarum Story Engine Plan and Tasks

Touchstone document. When grounding needed, read this first, then index.md, then build-queue.md. Dave direction 2026-12-25.

## Goal

Complete robust story engine for Vantarum Hive. Street level survival, clean air heat law debt space memory sold as privileges. Player starts with more need than safety. Leverage, loyalty, identity, deciding who pays when city pushes back.

Obsidian vault authoring source of truth, world-sim main primary head, Voyage JSON export target, bespoke runtime stable IDs hidden facts typed metadata Markdown bodies campaign state. LLM agents propose events, Python validates, only validated events commit, Renderer visible facts only.

## Current state, 2026-12-31

Corpus 238 objects, 218 ready, 20 draft objects, zero errors, zero warnings, zero gaps, zero boilerplate, zero one-way conflicts, 132 references resolved, 18 aliases, empty census one intentional requirements field. Tools 82, 41 test files, suite 342 passing verified live 2026-12-31, coverage 82 of 82, quality lint 100, parser gate 281 of 281, improvement areas empty and derived live. Release 0.3 cut 2026-12-27 on Dave approval, RELEASE.md still 0.3. Release 0.4 readiness review item 99 refreshed items 109, 122, 129, 136, 143, and 150, verdict ready to cut on Dave word, release-0-4-49.md draft, cut queued item 107 and asked once. Export schema version 2, runtime 238, Voyage 218, barred 20, quest branches 14 and 6, barred 8, zero leaks, zero drift. Quest graph coverage: 14 quests, 14 graphs, 14 covered, 0 exceptions, 0 uncovered, 0 errors. Route graph 18 locations, 19 routes, isolated zero. Hourly building cron active. Push batching per Dave 2026-12-27: commit locally each run, push to yakuzadave/world-sim main only at six unpushed increments, a Dave approved promotion or release cut or explicit request, or 24 hours since last push. Last world-sim push 3fab0f3bb76e188cff216c1217ec742fed8c061f on 2026-12-31 covering items 145 to 149, 510 files staged, verified head after a first attempt restarted the service and did not land. Push open line closed, two unpushed increments, items 150 and 151, carried into this run. Build Queue space slug vantarum-build-queue, save slot summaries synced with chain fields item 118, queue rows through item 157, set_queue_item upserts, lifecycle space actions validated with read back.

Types: abilities 19, attributes 12, resources 6, skills 18, triggers 13, locations 18, regions 6, routes 19, tables 15, realm 1, factions 12, NPCs 18, archetypes 13, items 20, traits 34, quests 14. Fourteen quest branch graphs, six ready and exported, The Unweighed Ash, The Cold Safe Receipt, The Mournlight Manifest, The Short Ration Verse, The Hand That Prayed Twice, The Wet Confession, The Ninth Bell Count, and The Gate Book Names graphs draft bespoke only and export barred, awaiting Dave promotion. Every quest now has a branch graph, coverage exceptions zero.

Awaiting Dave, asked once and not re-asked hourly: batch six, batch eight, batch nine, and batch ten promotion, twenty draft objects skill.walk_it_off, ability.finish_the_shift, table.brownout_spire_encounter, item.tarred_sump_boots, quest.the_short_ration_verse, skill.hold_the_toll_face, ability.name_the_water_price, table.gravewater_encounter, item.filter_bead_cord, quest.the_wet_confession, skill.ride_the_counterweight, ability.drop_with_the_load, table.furnace_belt_toll, item.ash_pan_lid, quest.the_ninth_bell_count, skill.call_the_queue, ability.pay_in_names, table.sintered_barrens_toll, item.shardwind_veil, quest.the_gate_book_names. Draft graph promotion for The Unweighed Ash, The Cold Safe Receipt, The Mournlight Manifest, The Short Ration Verse, The Hand That Prayed Twice, The Wet Confession, The Ninth Bell Count, and The Gate Book Names. Human play packets human-play-packet-50.md, human-play-packet-three-56.md, human-play-packet-four-59.md, human-play-packet-five-61.md, and human-play-packet-six-64.md promotion, packet two promoted 2026-12-29, and a hand run of any packet. Recorded transport transcript playtest-recorded-transport-47.md, three quest chain report three-quest-chain-54.md, terminal effects preview report terminal-effects-preview-55.md, terminal preview sweep terminal-preview-sweep-57.md, modifier 3 verification modifier-3-verification-58.md, quest graph coverage quest-graph-coverage-60.md, branch clean win audit branch-clean-win-audit-62.md, save slot round trip audit save-slot-round-trip-audit-63.md, save slot portable CLI audit save-slot-portable-cli-audit-65.md, and four quest chain report four-quest-chain-66.md promotion. Terminal effects proposal branch-terminal-effects-48.md, clock relief clamp at zero recommended, preview only in quest chain items 114, 120, and 126, effects land nowhere without approval. Release 0.4 cut item 107. Resolved 2026-12-29: batch five and batch seven promoted, clean_win modifier 3 fix applied to forged_debts and privilege_bypass and verified item 128, clean win reachability across all fourteen graphs audited item 141 and regenerated item 151 with zero unreachable terminals, face totals strong 18, success 140, failure 122. Model caller adapter item 86 is injectable transport only, RecordedFakeTransport in tests, external call refused without Dave approval, no live external call made.

## Architecture

Authoring layer: Markdown YAML front matter, one file per object, templates 37 active plus 6 archived space templates, Templater Python renderer, fmql queries, PyJSONCanvas maps, 14 canvases validated orphan free, quest branch canvas regenerated item 151 with 85 nodes and 84 edges, terminal effects canvas item 102 regenerated item 151 with 154 nodes and 139 edges, proposal labeled, quest chain canvas item 117 regenerated item 151 with 35 nodes and 36 edges, chain summary labels synced item 127.

Validation layer: audit_corpus, schema_lint, contract_validator, parser gate, rubric_scorer, quality_score with live improvement areas, route_graph, name ban list, quest recipe gate, table rows, parallel arrays, hidden fact IDs, repeated frontmatter boilerplate census.

Runtime layer: runtime_validator event schema hidden leak clock thresholds repair attempt, campaign_state validated application crisis reset, campaign persistence and save slots with name guard plus rename copy delete lifecycle behind the guard, scene_director deterministic proposals, trigger_engine arming cooldowns allowlist, story_router branch graphs, quest_branches fourteen quest graphs with quest_branch ids and lifecycle validation, six ready and eight draft, quest_graph_coverage item 135 with exceptions removed items 145 and 151 and export count checks, branch_sweep seed route diversity plus armed clock starts item 106, modifier sensitivity item 110, three quest chain route diversity item 119, four quest chain route diversity item 149, modifier 3 verification item 128, and branch clean win audit item 141 regenerated item 151 with zero unreachable terminals, router_loop router events into live loop with commit assertions, quest_chain multi quest session chain item 101 with terminal effects proposal preview flag item 114 dry run only, preview report item 120, and terminal_preview_sweep diversity sweep item 126, quest_state save slot quest position item 104, quest_chain_state chain plan save resume item 112, save slot chain summary fields item 118, terminal_effects proposal validator dry run only over 42 terminals, human_play_packet hand runnable packets items 105, 113, 125, 134, 140, and 147, save_slot_portable portable bundle export and import with validation before write and overwrite refusal item 142, CLI audit item 148 with bundle overwrite refusal, JSON error lines, usage errors on conflicting flags, and validation errors naming field path only, session_runner and multi scene runner, agent_runtime prompt chain loop with one repair and one revise, live_loop chaining scenes on committed state only with injectable handlers, playtest_transcript, playtest_transcript_two, and playtest_recorded_transport three scene seed 7 evidence with repair and hidden absence asserted, quest branch path routed to costly_win, recorded transport narration rubric 2.88 capped, model_caller injectable transport with hidden fact guard outbound and inbound and external refusal without Dave approval, save_slot_space validated lifecycle payloads with read back, vantarum_dice checks oracle clocks, corpus_query scene packets hidden count only, agent_packet role packets, save_slot_ui summaries and lifecycle payload suspected count only.

Export layer: export_compiler runtime bundle 238, Voyage export 218 ready only, 20 draft objects and 8 draft graphs barred, hidden stripped, export_diff leak alarm zero, stable ID ordering, Voyage round trip verified. Schema version 2 on runtime bundle, Voyage export, and export report, generated counts total byType byStatus, questBranches counts runtime voyage barred, ready graphs in Voyage with origin and promoted stripped, draft graphs barred and named, export_diff drift alarms for stamps, counts, graph lists, unsorted IDs, stray graphs, and draft graph leaks, zero drift verified items 89, 135, 143, and 151.

Operations layer: push_world_sim vault mapped snapshot, promote group promotion, new_object template creation, character_check point buy, character sheet, oracle deck, balance report, name lint, rename object, intake batch, batch_runner, queue_manager, queue_sync space payload parser, quest_graph_coverage audit, save_slot_space lifecycle payload validation, save_slot_portable bundle export and import, model_caller recorded transport, report_generator, orchestrator bundle and subagent prompts.

## Standing rules

Drafts draft bespoke only until Dave promotes, never self promote. Proposals labeled. Naming from material institutions trades debts saints numbers local slang, ban list applies. No em dash, no double hyphens. Hidden facts hidden until discovered. Every state change event. Heat and toxicity visible clocks thresholds 3, 6, 10 reset 6. Faction consequences over abstract difficulty. Every deal costs something. Most fights another route. Separate from Kepler-7.

Queue exhaustion directive: planning session, review corpus audit empty fields drafts Python playtest world-sim, assign self improvement tasks, append queue, continue. Never idle.

## Open tasks

Phases 1 to 9 complete, items 1 to 99 done including release 0.3 cut item 91 and release 0.4 readiness review item 99. Phase 10 items 100 to 106 done, item 107 release 0.4 cut execution blocked on Dave approval, asked once, not re-asked. Phase 11 items 108 to 115 done: Cold Safe Receipt branch graph, release 0.4 readiness refresh, modifier sensitivity sweep, content batch five, quest chain save resume, human play packet two, terminal effects in quest chain behind proposal flag, PLAN refresh. Phase 12 items 116 to 122 done: content expansion batch six, quest chain canvas, save slot chain summary, three quest chain route diversity, terminal effects preview report, Mournlight Manifest branch graph, release 0.4 readiness refresh two. Phase 13 items 123 to 129 done: PLAN refresh, content expansion batch seven, human play packet three, terminal effects preview diversity sweep, quest chain canvas chain summary sync, branch sweep modifier 3 verification, release 0.4 readiness refresh three. Phase 14 items 131 to 136 done: Short Ration Verse branch graph, Hand That Prayed Twice branch graph, content expansion batch eight, human play packet four, quest graph coverage audit, release 0.4 readiness refresh four. Phase 15 items 137 to 143 done: PLAN refresh, Wet Confession branch graph, content expansion batch nine, human play packet five, branch clean win audit, save slot export import round trip audit, release 0.4 readiness refresh five. Phase 16 items 144 to 151 done: PLAN refresh, Ninth Bell Count branch graph, content expansion batch ten, human play packet six, save slot portable bundle CLI audit, four quest chain route diversity, release 0.4 readiness refresh six, Gate Book Names branch graph. Item 152, this PLAN refresh, done 2026-12-31. Phase 17 items 153 to 157 in build-queue.md: content expansion batch eleven, human play packet seven, five quest chain route diversity, branch sweep armed conditional census, release 0.4 readiness refresh seven. Blocked work waits for Dave answers and does not stall the queue.

## Roadmap to complete engine, rescored 2026-12-31

Milestone 1, authoring complete: met for ready corpus, expansion continues in draft batches. Corpus 218 ready and 20 draft batch six, batch eight, batch nine, and batch ten objects, areas filled, 14 canvases current names and orphan free, world-sim sidecar reconciled, templates aligned. Eight draft branch graphs, human play packets one, three, four, five, and six, the recorded transport transcript, and chain, sweep, coverage, clean win, round trip, portable CLI audit, and four quest chain reports held awaiting Dave promotion. Every quest has a branch graph, coverage 14 of 14 with zero exceptions.

Milestone 2, runtime complete: met for deterministic and recorded handlers. Agent runtime, live loop, model caller adapter with recorded fake transport and hidden guard, save slot lifecycle in files and space, portable save slot bundle round trip item 142 and CLI audit item 148, quest chain with save resume, chain summary, and terminal effects preview, suite 342 passing, coverage 82 of 82. Recorded transport playtest item 96 done, narration rubric 2.88 capped. A live external model call remains unproven and needs Dave approval.

Milestone 3, export complete: met. Schema version 2, quest branch graphs in runtime and Voyage bundles, draft graph bar and leak alarm, generated counts, drift alarm zero, Voyage round trip verified.

Milestone 4, play proven: met on simulated evidence. Toll Trouble, Countinghouse, three quest arcs, live loop, quest branch, and recorded transport transcripts with validator repair, hidden absence, heat, debt, rest, faction standing, rubric 2.71, 2.75, and 2.88. Branch sweep item 94 found clean_win unreachable in forged_debts and privilege_bypass, modifier sensitivity item 110 priced the fix, Dave approved modifier 3, it was applied 2026-12-29, item 128 verified clean_win 509 of 10000 seeds against expected 0.05 with the modifier 2 counterfactual at 0, and item 141 audited all graphs with zero unreachable terminals, regenerated across fourteen graphs item 151. Armed clock starts item 106 showed crisis unreachable inside a single branch. Three quest chain item 119 showed clock carry is the only endogenous carry until terminal effects are approved, item 126 priced preview divergence across starting heat, and four quest chain item 149 priced a second carried clock, furnace escalation 0 at baseline toxicity 0 against 3997 of 10000 at carried toxicity 2. No human play session yet, numbers stay tunable, human play packets one, three, four, five, and six await promotion and all six packets await a hand run.

Milestone 5, story engine live: partly met. Prompt chain agents run on validated events with deterministic handlers, campaign persistence, save slots, scene packets, session summaries, execution logs with hidden counts only, model caller seam ready. Remaining proof is a Dave approved live model call and human play, neither assumed.

## Decision log pointers

Adopted defaults adopted-system-defaults-07.md. Alias map alias-map-21.md. Fact chains fact-chains-31.md. Playtest playtest-slice-32.md, playtest-live-loop-42.md, playtest-quest-branch-45.md, and playtest-recorded-transport-47.md. Branch sweep branch-route-sweep-46.md, terminal effects proposal branch-terminal-effects-48.md. Schema conventions schema-conventions-33.md. Promotion review promotion-review-34.md and promotion-packet-43.md, all eleven plus batch three promoted 2026-12-27. Python plan python-utility-plan-35.md. Codebase review codebase-review-36.md. Release release-0-2-41.md, release-0-3-44.md readiness, RELEASE.md 0.3 cut 2026-12-27, release-0-4-49.md readiness verdict ready to cut on Dave word. Branch clock starts branch-clock-starts-51.md, modifier sensitivity modifier-sensitivity-52.md, human play packets human-play-packet-50.md, human-play-packet-two-53.md, human-play-packet-three-56.md, human-play-packet-four-59.md, and human-play-packet-five-61.md, and human-play-packet-six-64.md, three quest chain three-quest-chain-54.md, terminal effects preview terminal-effects-preview-55.md, terminal preview sweep terminal-preview-sweep-57.md, modifier 3 verification modifier-3-verification-58.md, quest graph coverage quest-graph-coverage-60.md, branch clean win audit branch-clean-win-audit-62.md, save slot round trip audit save-slot-round-trip-audit-63.md, save slot portable CLI audit save-slot-portable-cli-audit-65.md, four quest chain four-quest-chain-66.md. Index index.md. Queue build-queue.md.

## Turn strategy, Dave 2026-12-25

Each turn combines planning step with larger execution slice. Review PLAN, queue, audit state, choose coherent bundle of related items, implement bundle, audit, update queue index space, commit push, report numbers and next bundle. Planning each turn, execution multiple items when safe, one increment rule superseded for chat turns, hourly runs keep one finished increment.

## Delegation layer, Dave 2026-12-25

Python delegates repetitive iterative tasks: batch_runner checks, queue_manager tracking, report_generator numbers, corpus_loader shared loading, audit and lint gates, export and diff, route graph, tests. Cognition reserved for design, naming, promotion, story judgment, planning bundles.

## Subagent orchestration, Dave 2026-12-25

Prompt library SUBAGENT_PROMPTS.md. Main agent orchestrator, subagents bounded slices fan out bulk actions, Python repetitive checks, cognition planning design promotion final audit commit push. Templates audit, content drafting, Python tool, rename, playtest, research, bulk edit, review. Independent slices parallel, dependent sequential, results evidence not canon.

## Dice and story routing, Dave 2026-12-25

story_router.py branch graphs dice outcomes strong success success failure, conditional branches clock fact standing resource, clock changes events, deterministic seed. vantarum_dice checks saves oracle clocks severity advantage. Trigger engine arming cooldowns allowlist, multi scene runner transcript.

## Acceptance rubric, Dave 2026-12-25

RUBRIC.md scoring scale gates component rubrics generated story alignment. rubric_scorer.py mechanical gates, acceptance average 2.0 promotion 2.5, subagents self score orchestrator gates Dave promotes.

## Data contracts, Dave 2026-12-25

CONTRACTS.md universal type template runtime contracts continuity rules. contract_validator.py mechanical gate zero errors corpus 238. Build at scale rubric plus contracts.

## Prompt chains, Dave 2026-12-25

PROMPT_CHAINS.md LangChain style templates graph chain actions contracts rubric. prompt_chain.py ten templates graph intake contract director mechanics faction npc validator repair renderer summarizer rubric commit.

## Parser expansion, Dave 2026-12-25

parser.py frontmatter body wiki links table rows hidden markers contract missing banned names rubric gate body words, folder summary, YAML error guard.

## Pydantic dataclasses, Dave 2026-12-25

models.py CorpusObject ExportFlags Event CampaignState Pydantic validation, RubricScore Branch dataclasses, activeQuest chain plan fields item 112. Corpus 238 models validate tests.
