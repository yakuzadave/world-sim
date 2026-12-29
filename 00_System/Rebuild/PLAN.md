---
id: vantarum.plan
type: plan
name: Vantarum Story Engine Plan and Tasks
status: ready
known: true
updated: 2026-12-29
tags:
  - vantarum/plan
  - vantarum/story-engine
---

# Vantarum Story Engine Plan and Tasks

Touchstone document. When grounding needed, read this first, then index.md, then build-queue.md. Dave direction 2026-12-25.

## Goal

Complete robust story engine for Vantarum Hive. Street level survival, clean air heat law debt space memory sold as privileges. Player starts with more need than safety. Leverage, loyalty, identity, deciding who pays when city pushes back.

Obsidian vault authoring source of truth, world-sim main primary head, Voyage JSON export target, bespoke runtime stable IDs hidden facts typed metadata Markdown bodies campaign state. LLM agents propose events, Python validates, only validated events commit, Renderer visible facts only.

## Current state, 2026-12-29

Corpus 213 objects, 208 ready, 5 draft objects, zero errors, zero warnings, zero gaps, zero boilerplate, zero one-way conflicts, 123 references resolved, 18 aliases, empty census one intentional requirements field. Tools 77, 35 test files, suite 261 passing verified live 2026-12-29, coverage 77 of 77, quality lint 100, parser gate 256 of 256, improvement areas empty and derived live. Release 0.3 cut 2026-12-27 on Dave approval, RELEASE.md still 0.3. Release 0.4 readiness review item 99 refreshed item 109, verdict ready to cut on Dave word, release-0-4-49.md draft, cut queued item 107 and asked once. Export schema version 2, runtime 213, Voyage 208, barred 5, quest branches 8 and 6, barred 2, zero leaks, zero drift. Hourly building cron active. Push batching per Dave 2026-12-27: commit locally each run, push to yakuzadave/world-sim main only at six unpushed increments, a Dave approved promotion or release cut or explicit request, or 24 hours since last push. Last world-sim push 34b4239e on 2026-12-28 covering promotions and items 106 to 109, then items 110 to 114 local, so 5 unpushed increments carried into this run and item 115 makes six, batched push due this run. Build Queue space slug vantarum-build-queue, save slot summaries synced, queue rows through item 115, set_queue_item upserts, lifecycle space actions validated with read back.

Types: abilities 14, attributes 12, resources 6, skills 13, triggers 13, locations 18, regions 6, routes 19, tables 10, realm 1, factions 12, NPCs 18, archetypes 13, items 15, traits 34, quests 9. Eight quest branch graphs, six ready and exported, The Unweighed Ash and The Cold Safe Receipt graphs draft bespoke only and export barred, awaiting Dave promotion. The Mournlight Manifest quest is draft with no branch graph yet.

Awaiting Dave, asked once and not re-asked hourly: batch five promotion, five draft objects skill.bell_tempo, ability.keep_the_beat, table.sintered_barrens_rumor, item.ferry_token, quest.the_mournlight_manifest. Draft graph promotion for The Unweighed Ash and The Cold Safe Receipt. Human play packets human-play-packet-50.md and human-play-packet-two-53.md promotion and a hand run. Recorded transport transcript playtest-recorded-transport-47.md promotion. Branch sweep clean_win fix for forged_debts and privilege_bypass, options in modifier-sensitivity-52.md, modifier 3 recommended. Terminal effects proposal branch-terminal-effects-48.md, clock relief clamp at zero recommended, preview only in quest chain item 114. Release 0.4 cut item 107. Model caller adapter item 86 is injectable transport only, RecordedFakeTransport in tests, external call refused without Dave approval, no live external call made.

## Architecture

Authoring layer: Markdown YAML front matter, one file per object, templates 37 active plus 6 archived space templates, Templater Python renderer, fmql queries, PyJSONCanvas maps, 13 canvases validated orphan free, quest branch canvas regenerated item 108 with 49 nodes and 48 edges, terminal effects canvas item 102 with 88 nodes after item 108 regeneration, proposal labeled.

Validation layer: audit_corpus, schema_lint, contract_validator, parser gate, rubric_scorer, quality_score with live improvement areas, route_graph, name ban list, quest recipe gate, table rows, parallel arrays, hidden fact IDs, repeated frontmatter boilerplate census.

Runtime layer: runtime_validator event schema hidden leak clock thresholds repair attempt, campaign_state validated application crisis reset, campaign persistence and save slots with name guard plus rename copy delete lifecycle behind the guard, scene_director deterministic proposals, trigger_engine arming cooldowns allowlist, story_router branch graphs, quest_branches eight quest graphs with quest_branch ids and lifecycle validation, six ready and two draft, branch_sweep seed route diversity plus armed clock starts item 106 and modifier sensitivity item 110, router_loop router events into live loop with commit assertions, quest_chain multi quest session chain item 101 with terminal effects proposal preview flag item 114 dry run only, quest_state save slot quest position item 104, quest_chain_state chain plan save resume item 112, terminal_effects proposal validator dry run only, human_play_packet hand runnable packets items 105 and 113, session_runner and multi scene runner, agent_runtime prompt chain loop with one repair and one revise, live_loop chaining scenes on committed state only with injectable handlers, playtest_transcript, playtest_transcript_two, and playtest_recorded_transport three scene seed 7 evidence with repair and hidden absence asserted, quest branch path routed to costly_win, recorded transport narration rubric 2.88 capped, model_caller injectable transport with hidden fact guard outbound and inbound and external refusal without Dave approval, save_slot_space validated lifecycle payloads with read back, vantarum_dice checks oracle clocks, corpus_query scene packets hidden count only, agent_packet role packets, save_slot_ui summaries and lifecycle payload suspected count only.

Export layer: export_compiler runtime bundle 213, Voyage export 208 ready only, 5 draft objects and 2 draft graphs barred, hidden stripped, export_diff leak alarm zero, stable ID ordering, Voyage round trip verified. Schema version 2 on runtime bundle, Voyage export, and export report, generated counts total byType byStatus, questBranches counts runtime voyage barred, ready graphs in Voyage with origin and promoted stripped, draft graphs barred and named, export_diff drift alarms for stamps, counts, graph lists, unsorted IDs, stray graphs, and draft graph leaks, zero drift verified item 89.

Operations layer: push_world_sim vault mapped snapshot, promote group promotion, new_object template creation, character_check point buy, character sheet, oracle deck, balance report, name lint, rename object, intake batch, batch_runner, queue_manager, queue_sync space payload parser, save_slot_space lifecycle payload validation, model_caller recorded transport, report_generator, orchestrator bundle and subagent prompts.

## Standing rules

Drafts draft bespoke only until Dave promotes, never self promote. Proposals labeled. Naming from material institutions trades debts saints numbers local slang, ban list applies. No em dash, no double hyphens. Hidden facts hidden until discovered. Every state change event. Heat and toxicity visible clocks thresholds 3, 6, 10 reset 6. Faction consequences over abstract difficulty. Every deal costs something. Most fights another route. Separate from Kepler-7.

Queue exhaustion directive: planning session, review corpus audit empty fields drafts Python playtest world-sim, assign self improvement tasks, append queue, continue. Never idle.

## Open tasks

Phases 1 to 9 complete, items 1 to 99 done including release 0.3 cut item 91 and release 0.4 readiness review item 99. Phase 10 items 100 to 106 done, item 107 release 0.4 cut execution blocked on Dave approval, asked once, not re-asked. Phase 11 items 108 to 114 done: Cold Safe Receipt branch graph, release 0.4 readiness refresh, modifier sensitivity sweep, content batch five, quest chain save resume, human play packet two, terminal effects in quest chain behind proposal flag. Item 115, this PLAN refresh, done 2026-12-29. Phase 12 planning session at item 115 completion, items 116 to 122 in build-queue.md: content expansion batch six, quest chain canvas, save slot chain summary, three quest chain route diversity, terminal effects preview report, Mournlight Manifest branch graph readiness, release 0.4 readiness refresh two. Blocked work waits for Dave answers and does not stall the queue.

## Roadmap to complete engine, rescored 2026-12-29

Milestone 1, authoring complete: met for ready corpus, expansion continues in draft batches. Corpus 208 ready and 5 draft batch five objects, areas filled, 13 canvases current names and orphan free, world-sim sidecar reconciled, templates aligned. Two draft branch graphs, two human play packets, and the recorded transport transcript held awaiting Dave promotion.

Milestone 2, runtime complete: met for deterministic and recorded handlers. Agent runtime, live loop, model caller adapter with recorded fake transport and hidden guard, save slot lifecycle in files and space, quest chain with save resume and terminal effects preview, suite 261 passing, coverage 77 of 77. Recorded transport playtest item 96 done, narration rubric 2.88 capped. A live external model call remains unproven and needs Dave approval.

Milestone 3, export complete: met. Schema version 2, quest branch graphs in runtime and Voyage bundles, draft graph bar and leak alarm, generated counts, drift alarm zero, Voyage round trip verified.

Milestone 4, play proven: met on simulated evidence. Toll Trouble, Countinghouse, three quest arcs, live loop, quest branch, and recorded transport transcripts with validator repair, hidden absence, heat, debt, rest, faction standing, rubric 2.71, 2.75, and 2.88. Branch sweep item 94 found clean_win unreachable in forged_debts and privilege_bypass, modifier sensitivity item 110 priced the fix, decision awaiting Dave. Armed clock starts item 106 showed crisis unreachable inside a single branch. No human play session yet, numbers stay tunable, human play packets items 105 and 113 await Dave promotion and a hand run.

Milestone 5, story engine live: partly met. Prompt chain agents run on validated events with deterministic handlers, campaign persistence, save slots, scene packets, session summaries, execution logs with hidden counts only, model caller seam ready. Remaining proof is a Dave approved live model call and human play, neither assumed.

## Decision log pointers

Adopted defaults adopted-system-defaults-07.md. Alias map alias-map-21.md. Fact chains fact-chains-31.md. Playtest playtest-slice-32.md, playtest-live-loop-42.md, playtest-quest-branch-45.md, and playtest-recorded-transport-47.md. Branch sweep branch-route-sweep-46.md, terminal effects proposal branch-terminal-effects-48.md. Schema conventions schema-conventions-33.md. Promotion review promotion-review-34.md and promotion-packet-43.md, all eleven plus batch three promoted 2026-12-27. Python plan python-utility-plan-35.md. Codebase review codebase-review-36.md. Release release-0-2-41.md, release-0-3-44.md readiness, RELEASE.md 0.3 cut 2026-12-27, release-0-4-49.md readiness verdict ready to cut on Dave word. Branch clock starts branch-clock-starts-51.md, modifier sensitivity modifier-sensitivity-52.md, human play packets human-play-packet-50.md and human-play-packet-two-53.md. Index index.md. Queue build-queue.md.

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

CONTRACTS.md universal type template runtime contracts continuity rules. contract_validator.py mechanical gate zero errors corpus 213. Build at scale rubric plus contracts.

## Prompt chains, Dave 2026-12-25

PROMPT_CHAINS.md LangChain style templates graph chain actions contracts rubric. prompt_chain.py ten templates graph intake contract director mechanics faction npc validator repair renderer summarizer rubric commit.

## Parser expansion, Dave 2026-12-25

parser.py frontmatter body wiki links table rows hidden markers contract missing banned names rubric gate body words, folder summary, YAML error guard.

## Pydantic dataclasses, Dave 2026-12-25

models.py CorpusObject ExportFlags Event CampaignState Pydantic validation, RubricScore Branch dataclasses, activeQuest chain plan fields item 112. Corpus 213 models validate tests.
