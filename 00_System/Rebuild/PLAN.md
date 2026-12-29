---
id: vantarum.plan
type: plan
name: Vantarum Story Engine Plan and Tasks
status: ready
known: true
updated: 2026-12-28
tags:
  - vantarum/plan
  - vantarum/story-engine
---

# Vantarum Story Engine Plan and Tasks

Touchstone document. When grounding needed, read this first, then index.md, then build-queue.md. Dave direction 2026-12-25.

## Goal

Complete robust story engine for Vantarum Hive. Street level survival, clean air heat law debt space memory sold as privileges. Player starts with more need than safety. Leverage, loyalty, identity, deciding who pays when city pushes back.

Obsidian vault authoring source of truth, world-sim main primary head, Voyage JSON export target, bespoke runtime stable IDs hidden facts typed metadata Markdown bodies campaign state. LLM agents propose events, Python validates, only validated events commit, Renderer visible facts only.

## Current state, 2026-12-28

Corpus 203 objects, 203 ready, 0 draft objects, zero errors, zero warnings, zero gaps, zero boilerplate, zero one-way conflicts, 118 references resolved, 18 aliases, empty census one intentional requirements field. Tools 72, 29 test files, suite 186 passing, coverage 72 of 72, quality lint 100, parser gate 246 of 246, improvement areas empty and derived live. Release 0.3 cut 2026-12-27 on Dave approval, RELEASE.md still 0.3. Release 0.4 readiness review item 99 verdict ready to cut on Dave word, release-0-4-49.md draft, cut queued item 107 and asked once. Export schema version 2, runtime 203, Voyage 203, quest branches 7 and 6, barred 1, zero leaks, zero drift. Hourly building cron active. Push batching per Dave 2026-12-27: commit locally each run, push to yakuzadave/world-sim main only at six unpushed increments, a Dave approved promotion or release cut or explicit request, or 24 hours since last push. Last world-sim push 42abfe77 on 2026-12-28 covering items 90 to 98, then item 99 local, so 1 unpushed increment carried into this run. Build Queue space slug vantarum-build-queue, save slot summaries synced, queue rows through item 107, set_queue_item upserts, lifecycle space actions validated with read back.

Types: abilities 12, attributes 12, resources 6, skills 11, triggers 13, locations 18, regions 6, routes 19, tables 8, realm 1, factions 12, NPCs 18, archetypes 13, items 13, traits 34, quests 7. Seven quest branch graphs, six ready and exported, The Unweighed Ash graph draft bespoke only and export barred, awaiting Dave promotion.

Awaiting Dave, asked once and not re-asked hourly: promote playtest transcripts playtest-live-loop-42.md, playtest-quest-branch-45.md, and playtest-recorded-transport-47.md plus the Unweighed Ash branch graph, all draft bespoke only origin claude_draft. Branch sweep clean_win fix for forged_debts and privilege_bypass, branch-route-sweep-46.md. Terminal effects proposal branch-terminal-effects-48.md, clock relief clamp at zero recommended. Release 0.4 cut. All corpus objects promoted by Dave 2026-12-27, no promotion backlog in corpus. Model caller adapter item 86 is injectable transport only, RecordedFakeTransport in tests, external call refused without Dave approval, no live external call made.

## Architecture

Authoring layer: Markdown YAML front matter, one file per object, templates 37 active plus 6 archived space templates, Templater Python renderer, fmql queries, PyJSONCanvas maps, 12 canvases validated orphan free, quest branch canvas item 98 with 43 nodes and 42 edges.

Validation layer: audit_corpus, schema_lint, contract_validator, parser gate, rubric_scorer, quality_score with live improvement areas, route_graph, name ban list, quest recipe gate, table rows, parallel arrays, hidden fact IDs, repeated frontmatter boilerplate census.

Runtime layer: runtime_validator event schema hidden leak clock thresholds repair attempt, campaign_state validated application crisis reset, campaign persistence and save slots with name guard plus rename copy delete lifecycle behind the guard, scene_director deterministic proposals, trigger_engine arming cooldowns allowlist, story_router branch graphs, quest_branches seven quest graphs with quest_branch ids and lifecycle validation, six ready and one draft, branch_sweep seed route diversity, router_loop router events into live loop with commit assertions, terminal_effects proposal validator dry run only, session_runner and multi scene runner, agent_runtime prompt chain loop with one repair and one revise, live_loop chaining scenes on committed state only with injectable handlers, playtest_transcript, playtest_transcript_two, and playtest_recorded_transport three scene seed 7 evidence with repair and hidden absence asserted, quest branch path routed to costly_win, recorded transport narration rubric 2.88 capped, model_caller injectable transport with hidden fact guard outbound and inbound and external refusal without Dave approval, save_slot_space validated lifecycle payloads with read back, vantarum_dice checks oracle clocks, corpus_query scene packets hidden count only, agent_packet role packets, save_slot_ui summaries and lifecycle payload suspected count only.

Export layer: export_compiler runtime bundle 203, Voyage export 203 ready only, 1 draft graph barred, hidden stripped, export_diff leak alarm zero, stable ID ordering, Voyage round trip verified. Schema version 2 on runtime bundle, Voyage export, and export report, generated counts total byType byStatus, questBranches counts runtime voyage barred, ready graphs in Voyage with origin and promoted stripped, draft graphs barred and named, export_diff drift alarms for stamps, counts, graph lists, unsorted IDs, stray graphs, and draft graph leaks, zero drift verified item 89.

Operations layer: push_world_sim vault mapped snapshot, promote group promotion, new_object template creation, character_check point buy, character sheet, oracle deck, balance report, name lint, rename object, intake batch, batch_runner, queue_manager, queue_sync space payload parser, save_slot_space lifecycle payload validation, model_caller recorded transport, report_generator, orchestrator bundle and subagent prompts.

## Standing rules

Drafts draft bespoke only until Dave promotes, never self promote. Proposals labeled. Naming from material institutions trades debts saints numbers local slang, ban list applies. No em dash, no double hyphens. Hidden facts hidden until discovered. Every state change event. Heat and toxicity visible clocks thresholds 3, 6, 10 reset 6. Faction consequences over abstract difficulty. Every deal costs something. Most fights another route. Separate from Kepler-7.

Queue exhaustion directive: planning session, review corpus audit empty fields drafts Python playtest world-sim, assign self improvement tasks, append queue, continue. Never idle.

## Open tasks

Phases 1 to 9 complete, items 1 to 99 done including release 0.3 cut item 91 and release 0.4 readiness review item 99. Phase 10, planning session 2026-12-28 at item 99 completion: 100 PLAN current state refresh post 0.4 review, this item; 101 multi quest session chain through router_loop; 102 terminal effects canvas, proposal labeled; 103 content expansion batch four rubric scored; 104 save slot quest state resume mid graph; 105 human play packet Dave can run by hand; 106 branch sweep armed clock starts; 107 release 0.4 cut execution, only on Dave approval.

## Roadmap to complete engine, rescored 2026-12-28

Milestone 1, authoring complete: met. Corpus 203 ready, zero draft objects, areas filled, canvases current names and orphan free, world-sim sidecar reconciled, templates aligned. Three draft playtest transcripts and the draft Unweighed Ash branch graph held awaiting Dave promotion, quest branch canvas item 98 done.

Milestone 2, runtime complete: met for deterministic and recorded handlers. Agent runtime, live loop, model caller adapter with recorded fake transport and hidden guard, save slot lifecycle in files and space, suite 186 passing, coverage 72 of 72. Recorded transport playtest item 96 done, narration rubric 2.88 capped. A live external model call remains unproven and needs Dave approval.

Milestone 3, export complete: met. Schema version 2, quest branch graphs in runtime and Voyage bundles, draft graph bar and leak alarm, generated counts, drift alarm zero, Voyage round trip verified.

Milestone 4, play proven: met on simulated evidence. Toll Trouble, Countinghouse, three quest arcs, live loop, quest branch, and recorded transport transcripts with validator repair, hidden absence, heat, debt, rest, faction standing, rubric 2.71, 2.75, and 2.88. Branch sweep item 94 found clean_win unreachable in forged_debts and privilege_bypass, fix awaiting Dave. No human play session yet, numbers stay tunable, human play packet queued item 105.

Milestone 5, story engine live: partly met. Prompt chain agents run on validated events with deterministic handlers, campaign persistence, save slots, scene packets, session summaries, execution logs with hidden counts only, model caller seam ready. Remaining proof is a Dave approved live model call and human play, neither assumed.

## Decision log pointers

Adopted defaults adopted-system-defaults-07.md. Alias map alias-map-21.md. Fact chains fact-chains-31.md. Playtest playtest-slice-32.md, playtest-live-loop-42.md, playtest-quest-branch-45.md, and playtest-recorded-transport-47.md. Branch sweep branch-route-sweep-46.md, terminal effects proposal branch-terminal-effects-48.md. Schema conventions schema-conventions-33.md. Promotion review promotion-review-34.md and promotion-packet-43.md, all eleven plus batch three promoted 2026-12-27. Python plan python-utility-plan-35.md. Codebase review codebase-review-36.md. Release release-0-2-41.md, release-0-3-44.md readiness, RELEASE.md 0.3 cut 2026-12-27, release-0-4-49.md readiness verdict ready to cut on Dave word. Index index.md. Queue build-queue.md.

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

CONTRACTS.md universal type template runtime contracts continuity rules. contract_validator.py mechanical gate zero errors corpus 203. Build at scale rubric plus contracts.

## Prompt chains, Dave 2026-12-25

PROMPT_CHAINS.md LangChain style templates graph chain actions contracts rubric. prompt_chain.py ten templates graph intake contract director mechanics faction npc validator repair renderer summarizer rubric commit.

## Parser expansion, Dave 2026-12-25

parser.py frontmatter body wiki links table rows hidden markers contract missing banned names rubric gate body words, folder summary, YAML error guard.

## Pydantic dataclasses, Dave 2026-12-25

models.py CorpusObject ExportFlags Event CampaignState Pydantic validation, RubricScore Branch dataclasses. Corpus 203 models validate tests.
