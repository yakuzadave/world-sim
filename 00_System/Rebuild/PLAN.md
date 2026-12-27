---
id: vantarum.plan
type: plan
name: Vantarum Story Engine Plan and Tasks
status: ready
known: true
updated: 2026-12-26
tags:
  - vantarum/plan
  - vantarum/story-engine
---

# Vantarum Story Engine Plan and Tasks

Touchstone document. When grounding needed, read this first, then index.md, then build-queue.md. Dave direction 2026-12-25.

## Goal

Complete robust story engine for Vantarum Hive. Street level survival, clean air heat law debt space memory sold as privileges. Player starts with more need than safety. Leverage, loyalty, identity, deciding who pays when city pushes back.

Obsidian vault authoring source of truth, world-sim main primary head, Voyage JSON export target, bespoke runtime stable IDs hidden facts typed metadata Markdown bodies campaign state. LLM agents propose events, Python validates, only validated events commit, Renderer visible facts only.

## Current state, 2026-12-26

Corpus 198 objects, 193 ready, 5 draft, zero errors, zero warnings, zero gaps, zero boilerplate, zero one-way conflicts, 116 references resolved, 18 aliases, empty census one intentional requirements field. Tools 64, 20 test files, suite 110 passing, coverage 64 of 64, quality lint 100, parser gate 241 of 241, improvement areas empty and derived live. Release 0.2 cut, RELEASE.md and release-0-2-41.md. Release 0.3 readiness review done item 83, release-0-3-44.md, verdict ready to cut on Dave word, no technical blocker, RELEASE.md stays 0.2 until Dave approves, cut queued as item 91. Hourly building cron active, push to yakuzadave/world-sim main each increment, last verified head 59b1a6e0673a9601d1fe6ec776e011bee025dc3d at item 82, item 83 push open line carried into this run. Build Queue space slug vantarum-build-queue, with save slot summaries synced, queue rows backfilled through item 83, set_queue_item upserts past the original seed, phase 8 rows 84 to 91 syncing this run.

Types: abilities 11, attributes 12, resources 6, skills 9, triggers 13, locations 18, regions 6, routes 19, tables 7, realm 1, factions 12, NPCs 18, archetypes 13, items 13, traits 34, quests 6.

Awaiting Dave, asked once and not re-asked hourly: item 71 and item 82, promotion options for five item 72 draft objects, three items and two abilities, plus six quest branch graphs, option A promote five now recommended in promotion-packet-43.md; item 79 live loop playtest transcript draft; item 91 release 0.3 cut approval. Drafts stay draft, bespoke only, origin claude_draft. Graph promotion tooling done item 85: quest_branch ids, validator accepts ready graphs, promote.py covers JSON graphs, dry run verified, all six graphs still draft awaiting Dave.

## Architecture

Authoring layer: Markdown YAML front matter, one file per object, templates 37 active plus 6 archived space templates, Templater Python renderer, fmql queries, PyJSONCanvas maps, 11 canvases validated orphan free.

Validation layer: audit_corpus, schema_lint, contract_validator, parser gate, rubric_scorer, quality_score with live improvement areas, route_graph, name ban list, quest recipe gate, table rows, parallel arrays, hidden fact IDs, repeated frontmatter boilerplate census.

Runtime layer: runtime_validator event schema hidden leak clock thresholds repair attempt, campaign_state validated application crisis reset, campaign persistence and save slots with name guard plus rename copy delete lifecycle behind the guard, scene_director deterministic proposals, trigger_engine arming cooldowns allowlist, story_router branch graphs, quest_branches six quest graphs, session_runner and multi scene runner, agent_runtime prompt chain loop with one repair and one revise, live_loop chaining scenes on committed state only with injectable handlers, playtest_transcript three scene seed 7 evidence with repair and hidden absence asserted, vantarum_dice checks oracle clocks, corpus_query scene packets hidden count only, agent_packet role packets, save_slot_ui summaries and lifecycle payload suspected count only.

Export layer: export_compiler runtime bundle 198, Voyage export 193 ready only, 5 draft barred, hidden stripped, export_diff leak alarm zero, stable ID ordering, Voyage round trip verified. Schema version stamp 1 on runtime bundle, Voyage export, and export report, with generated counts total byType byStatus and export_diff drift alarms for missing stale mismatched stamps and count drift, done item 80, zero drift verified.

Operations layer: push_world_sim vault mapped snapshot, promote group promotion, new_object template creation, character_check point buy, character sheet, oracle deck, balance report, name lint, rename object, intake batch, batch_runner, queue_manager, queue_sync space payload parser, report_generator, orchestrator bundle and subagent prompts.

## Standing rules

Drafts draft bespoke only until Dave promotes, never self promote. Proposals labeled. Naming from material institutions trades debts saints numbers local slang, ban list applies. No em dash, no double hyphens. Hidden facts hidden until discovered. Every state change event. Heat and toxicity visible clocks thresholds 3, 6, 10 reset 6. Faction consequences over abstract difficulty. Every deal costs something. Most fights another route. Separate from Kepler-7.

Queue exhaustion directive: planning session, review corpus audit empty fields drafts Python playtest world-sim, assign self improvement tasks, append queue, continue. Never idle.

## Open tasks

Phases 1 to 7 complete except item 71, quest branch promotion, blocked on Dave call, options refreshed in item 82 promotion packet. Phase 8, planning session 2026-12-26 at item 83 completion: 84 PLAN current state refresh post 0.3 review, this item; 85 quest branch graph promotion tooling; 86 live model caller adapter with recorded fake transport, no external call without Dave word; 87 content expansion batch three rubric scored; 88 save slot lifecycle space actions; 89 quest branch graphs in export bundle; 90 playtest transcript two quest branch path; 91 release 0.3 cut execution on Dave approval, else readiness recheck.

## Roadmap to complete engine, rescored 2026-12-26

Milestone 1, authoring complete: met except promotion. Areas filled, empty areas zero, canvases current names and orphan free, world-sim sidecar reconciled, templates aligned. Five draft objects, six quest branch graphs, and the item 79 transcript held with reasons, awaiting Dave, options in promotion-packet-43.md.

Milestone 2, runtime complete: met for deterministic handlers. Shared loader, trigger engine, multi scene runner, character sheet, oracle deck, balance and name lint gates, agent runtime and live loop, save slot lifecycle, suite 110 passing, coverage 64 of 64. Live model handlers are injectable and unproven, item 79 transcript is the deterministic evidence, item 86 builds the adapter seam.

Milestone 3, export complete: met. Diff report, Voyage round trip, stable ordering, draft leak alarm zero, schema version stamp 1 with generated counts and drift alarm, zero drift. Quest branch graphs are not yet in the export bundle, item 89.

Milestone 4, play proven: met on simulated evidence. Toll Trouble playtest, Countinghouse slice, three quest arcs simulated, live loop three scene transcript with validator repair, hidden facts, heat, debt, rest, faction standing scored against rubric. No human play session yet, numbers stay tunable. Item 90 routes a quest branch path through the live loop.

Milestone 5, story engine live: partly met. Prompt chain agents Director, Mechanics, Faction, NPC, Validator, Renderer, Summarizer run on validated events with deterministic handlers, campaign persistence, save slots, scene packets, session summaries, execution logs with hidden counts only. A live model caller through the same handlers is the remaining proof, item 86, no external call without Dave word.

## Decision log pointers

Adopted defaults adopted-system-defaults-07.md. Alias map alias-map-21.md. Fact chains fact-chains-31.md. Playtest playtest-slice-32.md and playtest-live-loop-42.md. Schema conventions schema-conventions-33.md. Promotion review promotion-review-34.md and promotion-packet-43.md. Python plan python-utility-plan-35.md. Codebase review codebase-review-36.md. Release release-0-2-41.md and release-0-3-44.md readiness. Index index.md. Queue build-queue.md.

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

CONTRACTS.md universal type template runtime contracts continuity rules. contract_validator.py mechanical gate zero errors corpus 198. Build at scale rubric plus contracts.

## Prompt chains, Dave 2026-12-25

PROMPT_CHAINS.md LangChain style templates graph chain actions contracts rubric. prompt_chain.py ten templates graph intake contract director mechanics faction npc validator repair renderer summarizer rubric commit.

## Parser expansion, Dave 2026-12-25

parser.py frontmatter body wiki links table rows hidden markers contract missing banned names rubric gate body words, folder summary, YAML error guard.

## Pydantic dataclasses, Dave 2026-12-25

models.py CorpusObject ExportFlags Event CampaignState Pydantic validation, RubricScore Branch dataclasses. Corpus 198 models validate tests.
