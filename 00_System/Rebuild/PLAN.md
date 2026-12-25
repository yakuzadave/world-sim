---
id: vantarum.plan
type: plan
name: Vantarum Story Engine Plan and Tasks
status: ready
known: true
updated: 2026-12-25
tags:
  - vantarum/plan
  - vantarum/story-engine
---

# Vantarum Story Engine Plan and Tasks

Touchstone document. When grounding needed, read this first, then index.md, then build-queue.md. Dave direction 2026-12-25.

## Goal

Complete robust story engine for Vantarum Hive. Street level survival, clean air heat law debt space memory sold as privileges. Player starts with more need than safety. Leverage, loyalty, identity, deciding who pays when city pushes back.

Obsidian vault authoring source of truth, world-sim main primary head, Voyage JSON export target, bespoke runtime stable IDs hidden facts typed metadata Markdown bodies campaign state. LLM agents propose events, Python validates, only validated events commit, Renderer visible facts only.

## Current state, 2026-12-25

Corpus 193 objects, 136 ready, 57 draft, zero errors, zero warnings, zero gaps, zero boilerplate, zero one-way conflicts, 116 references, 18 aliases. Tools 36 Python files, 2873 lines. Hourly building cron active, push to yakuzadave/world-sim main each increment. Build Queue space slug vantarum-build-queue.

Types: abilities 9, attributes 12, resources 6, skills 9, triggers 13, locations 18, regions 6, routes 19, tables 7, realm 1, factions 12, NPCs 18, archetypes 13, items 10, traits 34, quests 6.

## Architecture

Authoring layer: Markdown YAML front matter, one file per object, templates 32 active, Templater Python renderer, fmql queries, PyJSONCanvas maps.

Validation layer: audit_corpus, schema_lint, route_graph, name ban list, quest recipe gate, table rows, parallel arrays, hidden fact IDs.

Runtime layer: runtime_validator event schema hidden leak clock thresholds repair attempt, campaign_state validated application crisis reset, scene_director deterministic proposals, session_runner scene check event rest summary, vantarum_dice checks oracle clocks, corpus_query scene packets hidden count only.

Export layer: export_compiler runtime bundle, Voyage export ready only, draft barred, hidden stripped.

Operations layer: push_world_sim vault mapped snapshot, promote group promotion, new_object template creation, character_check point buy.

## Standing rules

Drafts draft bespoke only until Dave promotes, never self promote. Proposals labeled. Naming from material institutions trades debts saints numbers local slang, ban list applies. No em dash, no double hyphens. Hidden facts hidden until discovered. Every state change event. Heat and toxicity visible clocks thresholds 3, 6, 10 reset 6. Faction consequences over abstract difficulty. Every deal costs something. Most fights another route. Separate from Kepler-7.

Queue exhaustion directive: planning session, review corpus audit empty fields drafts Python playtest world-sim, assign self improvement tasks, append queue, continue. Never idle.

## Open tasks

Phase 2 remaining: 33 export hardening, 34 canvas refresh, 35 world-sim reconciliation, 36 playtest slice two Toll Trouble.

Phase 3 assigned: 37 shared corpus loader, 38 test expansion, 39 tools README, 40 build corpus guard, 41 promotion review two, 42 areas completion, 43 character sheet, 44 oracle deck, 45 balance report, 46 name lint, 47 rename object, 48 intake batch, 49 multi scene runner, 50 trigger engine.

## Roadmap to complete engine

Milestone 1, authoring complete: areas filled, drafts promoted or held with reasons, canvases current names, world-sim sidecar reconciled, templates aligned.

Milestone 2, runtime complete: shared loader, trigger engine, multi scene runner transcript, character sheet, oracle deck, balance and name lint gates, test suite covering every script.

Milestone 3, export complete: diff report, Voyage round trip, schema versioning, stable ordering, draft leak alarm.

Milestone 4, play proven: Toll Trouble playtest, Countinghouse replay through session runner, three quest arcs simulated, hidden facts, heat, debt, rest, faction standing scored.

Milestone 5, story engine live: Director, Mechanics, Faction, NPC, Validator, Renderer, Summarizer agents on validated events, campaign state persistence, scene packets, session summaries.

## Decision log pointers

Adopted defaults adopted-system-defaults-07.md. Alias map alias-map-21.md. Fact chains fact-chains-31.md. Playtest playtest-slice-32.md. Schema conventions schema-conventions-33.md. Promotion review promotion-review-34.md. Python plan python-utility-plan-35.md. Codebase review codebase-review-36.md. Index index.md. Queue build-queue.md.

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

CONTRACTS.md universal type template runtime contracts continuity rules. contract_validator.py mechanical gate zero errors corpus 193. Build at scale rubric plus contracts.

## Prompt chains, Dave 2026-12-25

PROMPT_CHAINS.md LangChain style templates graph chain actions contracts rubric. prompt_chain.py ten templates graph intake contract director mechanics faction npc validator repair renderer summarizer rubric commit.

## Parser expansion, Dave 2026-12-25

parser.py frontmatter body wiki links table rows hidden markers contract missing banned names rubric gate body words, folder summary, YAML error guard.

## Pydantic dataclasses, Dave 2026-12-25

models.py CorpusObject ExportFlags Event CampaignState Pydantic validation, RubricScore Branch dataclasses. Corpus 193 models validate tests.
