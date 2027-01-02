---
id: vantarum.plan
type: plan
name: Vantarum Story Engine Plan and Tasks
status: ready
known: true
updated: 2027-01-02
tags:
  - vantarum/plan
  - vantarum/story-engine
---

# Vantarum Story Engine Plan and Tasks

Touchstone document. When grounding needed, read this first, then index.md, then build-queue.md. Dave direction 2026-12-25.

## Goal

Complete robust story engine for Vantarum Hive. Street level survival, clean air heat law debt space memory sold as privileges. Player starts with more need than safety. Leverage, loyalty, identity, deciding who pays when city pushes back.

Obsidian vault authoring source of truth, world-sim main primary head, Voyage JSON export target, bespoke runtime stable IDs hidden facts typed metadata Markdown bodies campaign state. LLM agents propose events, Python validates, only validated events commit, Renderer visible facts only.

## Current state, 2027-01-02

Corpus 258 objects, 243 ready, 15 draft objects, zero errors, zero warnings, zero gaps, zero boilerplate, zero one-way conflicts, 140 references resolved, 18 aliases, empty census one intentional requirements field. Tools 82, 41 test files, suite 373 passing, coverage 82 of 82, quality lint 100, parser gate 301 of 301, improvement areas empty and derived live. Release 0.4 cut 2026-12-31 on Dave approval, RELEASE.md 0.4. Release 0.5 readiness review refreshed item 176 verdict ready to cut on Dave word, release-0-5-72.md draft bespoke only, delta since 0.4 is 52 files, 3923 insertions, 125 deletions covering items 156 and 158 to 175, cut queued item 170 blocked on Dave. Export schema version 2, runtime 258, Voyage 243, barred 15, quest branches 17 and 14, barred 3, zero leaks, zero drift. Quest graph coverage: 18 quests, 17 graphs, 17 covered, 1 named exception quest.the_sealed_writ_box, 0 uncovered, 0 errors. Route graph 18 locations, 19 routes, isolated zero. Hourly building cron active. Push batching per Dave 2026-12-27: commit locally each run, push to yakuzadave/world-sim main only at six unpushed increments, a Dave approved promotion or release cut or explicit request, or 24 hours since last push. Last recorded world-sim push 9b86574a covering promotions, release 0.4 cut, and items 156 to 158. Items 159 to 177 are eighteen unpushed increments, this PLAN refresh is the nineteenth, batched push attempts restarted the service with the head verified unchanged each time, most recently before this run, so the push stays one open line and the next run pushes the snapshot. Build Queue space slug vantarum-build-queue, queue rows through item 184, set_queue_item upserts, lifecycle space actions validated with read back.

Types: abilities 23, attributes 12, resources 6, skills 22, triggers 13, locations 18, regions 6, routes 19, tables 19, realm 1, factions 12, NPCs 18, archetypes 13, items 24, traits 34, quests 18. Seventeen quest branch graphs, fourteen ready and exported, the Second Soft Glove, The Settling Seals, and The Stamped Tag Row graphs draft and barred. The Sealed Writ Box is the one quest without a branch graph, queued item 179. Armed conditional census item 156: standing conditionals repeat across factions, privilege_bypass self armed at baseline. Fact conditional chain item 175 and terminal preview chain refresh item 177 measured full chain divergence: at starting heat 1, diverged terminals 2893 of 10000 chains across 5 of 17 graphs, final state diverged 10000 of 10000, invalid preview terminals 1093 across three starts, mostly heat plus 2 refused whole at the clock cap.

Awaiting Dave, asked once and not re-asked hourly: release 0.5 cut or hold, asked item 163, cut queued item 170. Batch twelve, thirteen, and fourteen fifteen draft objects, asked items 160, 166, and 173. The Second Soft Glove, The Settling Seals, and The Stamped Tag Row draft branch graphs, asked items 159, 165, and 172. Human play packets eight, nine, and ten, asked items 161, 167, and 174. Armed conditional census, standing repeat pair chain, resource conditional chain, terminal effects census, fact conditional chain, and terminal preview chain refresh reports, asked items 156, 162, 168, 169, 175, and 177. Terminal effects proposal branch-terminal-effects-48.md, preview only, effects land nowhere without approval, not part of the Dec 31 promotion approval, clock bounds rule queued item 182 because both floor and cap refuse terminals whole as measured item 177. A hand run of any human play packet, packets one to seven ready and packets eight to ten draft. A live external model call, model caller adapter item 86 is injectable transport only, RecordedFakeTransport in tests, external call refused without Dave approval, no live external call made. Resolved 2026-12-31: pending promotions executed, twenty five corpus objects, eight quest branch graphs, and twenty packets, transcript, and reports promoted ready, release 0.4 cut item 107. Resolved 2026-12-29: clean_win modifier 3 fix applied and verified, zero unreachable terminals.

## Architecture

Authoring layer: Markdown YAML front matter, one file per object, templates 37 active plus 6 archived space templates, Templater Python renderer, fmql queries, PyJSONCanvas maps, 14 canvases validated orphan free, quest branch canvas regenerated item 159 with 91 nodes, terminal effects canvas regenerated item 159 with 165 nodes, proposal labeled, quest chain canvas regenerated item 159 with 36 nodes, chain summary labels synced item 127.

Validation layer: audit_corpus, schema_lint, contract_validator, parser gate, rubric_scorer, quality_score with live improvement areas, route_graph, name ban list, quest recipe gate, table rows, parallel arrays, hidden fact IDs, repeated frontmatter boilerplate census.

Runtime layer: runtime_validator event schema hidden leak clock thresholds repair attempt, campaign_state validated application crisis reset, campaign persistence and save slots with name guard plus rename copy delete lifecycle behind the guard, scene_director deterministic proposals, trigger_engine arming cooldowns allowlist, story_router branch graphs, quest_branches seventeen quest graphs with quest_branch ids and lifecycle validation, fourteen ready and three draft, quest_graph_coverage item 135 with one named exception for The Sealed Writ Box queued item 179, branch_sweep seed route diversity plus armed clock starts item 106, modifier sensitivity item 110, three, four, and five quest chain route diversity items 119, 149, and 155, armed conditional census item 156, standing repeat pair chain item 162, resource conditional chain item 168, terminal effects census item 169, fact conditional chain item 175, terminal preview chain refresh item 177 with full 17 graph chain divergence and clock bounds refusal counts, modifier 3 verification item 128, and branch clean win audit item 141 with zero unreachable terminals, router_loop router events into live loop with commit assertions, quest_chain multi quest session chain item 101 with terminal effects proposal preview flag item 114 dry run only, preview report item 120, and terminal_preview_sweep diversity sweep item 126, quest_state save slot quest position item 104, quest_chain_state chain plan save resume item 112, save slot chain summary fields item 118, terminal_effects proposal validator dry run only over 48 terminals with census mode item 169, human_play_packet hand runnable packets items 105, 113, 125, 134, 140, 147, 154, 161, 167, and 174, save_slot_portable portable bundle export and import with validation before write and overwrite refusal item 142, CLI audit item 148 with bundle overwrite refusal, JSON error lines, usage errors on conflicting flags, and validation errors naming field path only, session_runner and multi scene runner, agent_runtime prompt chain loop with one repair and one revise, live_loop chaining scenes on committed state only with injectable handlers, playtest_transcript, playtest_transcript_two, and playtest_recorded_transport three scene seed 7 evidence with repair and hidden absence asserted, quest branch path routed to costly_win, recorded transport narration rubric 2.88 capped, model_caller injectable transport with hidden fact guard outbound and inbound and external refusal without Dave approval, save_slot_space validated lifecycle payloads with read back, vantarum_dice checks oracle clocks, corpus_query scene packets hidden count only, agent_packet role packets, save_slot_ui summaries and lifecycle payload suspected count only.

Export layer: export_compiler runtime bundle 258, Voyage export 243 ready only, 15 draft objects and 3 draft graphs barred, hidden stripped, export_diff leak alarm zero, stable ID ordering, Voyage round trip verified. Schema version 2 on runtime bundle, Voyage export, and export report, generated counts total byType byStatus, questBranches counts runtime voyage barred, ready graphs in Voyage with origin and promoted stripped, export_diff drift alarms for stamps, counts, graph lists, unsorted IDs, stray graphs, and draft graph leaks, zero drift verified item 178.

Operations layer: push_world_sim vault mapped snapshot, promote group promotion, new_object template creation, character_check point buy, character sheet, oracle deck, balance report, name lint, rename object, intake batch, batch_runner, queue_manager, queue_sync space payload parser, quest_graph_coverage audit, save_slot_space lifecycle payload validation, save_slot_portable bundle export and import, model_caller recorded transport, report_generator, orchestrator bundle and subagent prompts.

## Standing rules

Drafts draft bespoke only until Dave promotes, never self promote. Proposals labeled. Naming from material institutions trades debts saints numbers local slang, ban list applies. No em dash, no double hyphens. Hidden facts hidden until discovered. Every state change event. Heat and toxicity visible clocks thresholds 3, 6, 10 reset 6. Faction consequences over abstract difficulty. Every deal costs something. Most fights another route. Separate from Kepler-7.

Queue exhaustion directive: planning session, review corpus audit empty fields drafts Python playtest world-sim, assign self improvement tasks, append queue, continue. Never idle.

## Open tasks

Phases 1 to 20 complete except item 170. Phase 20 items 172 to 177 done: Stamped Tag Row branch graph, content expansion batch fourteen, human play packet ten, fact conditional chain sweep, release 0.5 readiness refresh, terminal effects preview chain refresh. Item 178, this PLAN refresh, done 2027-01-02. Phase 21 items 179 to 184 in build-queue.md: Sealed Writ Box branch graph, content expansion batch fifteen, human play packet eleven, clock bounds rule proposal, terminal effects canvas refresh at 17 graphs, release 0.5 readiness refresh two. Item 170 release 0.5 cut execution stays blocked on Dave approval. Blocked work waits for Dave answers and does not stall the queue.

## Roadmap to complete engine, rescored 2027-01-02

Milestone 1, authoring complete: met for ready corpus, expansion continues in draft batches. Corpus 258 objects, 243 ready and 15 draft, areas filled, 14 canvases current names and orphan free, world-sim sidecar reconciled, templates aligned. One quest without a branch graph, The Sealed Writ Box, queued item 179. Batch twelve to fourteen drafts, three draft graphs, packets eight to ten, and chain and census reports awaiting Dave promotion.

Milestone 2, runtime complete: met for deterministic and recorded handlers. Agent runtime, live loop, model caller adapter with recorded fake transport and hidden guard, save slot lifecycle in files and space, portable save slot bundle, quest chain with save resume and terminal effects preview, suite 373 passing, coverage 82 of 82. A live external model call remains unproven and needs Dave approval.

Milestone 3, export complete: met. Schema version 2, quest branch graphs in runtime and Voyage bundles 17 and 14 barred 3, leak alarm, generated counts, drift alarm zero, Voyage round trip verified. Release 0.5 readiness verdict refreshed item 176 ready to cut on Dave word, item 170.

Milestone 4, play proven: met on simulated evidence. Transcripts with validator repair, hidden absence, heat, debt, rest, faction standing, rubric 2.71, 2.75, and 2.88. Clean win reachability audited zero unreachable terminals. Armed clock starts showed crisis unreachable inside a single branch. Chain sweeps priced clock, standing, resource, and fact carry, five quest chain item 155, conditional census item 156, standing repeat pair chain item 162, resource conditional chain item 168, fact conditional chain item 175. Terminal effects census item 169 recounts proposed effects over all terminals then on disk, proposal still unapproved. Terminal preview chain refresh item 177 chained all 17 graphs: diverged terminals 2893 of 10000 at starting heat 1, final state diverged every chain, invalid preview terminals 1093 across three starts, so a clock bounds rule is queued item 182 before terminal effects can land. No human play session yet, numbers stay tunable, human play packets one to seven ready, packets eight to ten draft, all awaiting a hand run.

Milestone 5, story engine live: partly met. Prompt chain agents run on validated events with deterministic handlers, campaign persistence, save slots, scene packets, session summaries, execution logs with hidden counts only, model caller seam ready. Remaining proof is a Dave approved live model call and human play, neither assumed.

## Decision log pointers

Adopted defaults adopted-system-defaults-07.md. Alias map alias-map-21.md. Fact chains fact-chains-31.md. Playtest playtest-slice-32.md, playtest-live-loop-42.md, playtest-quest-branch-45.md, and playtest-recorded-transport-47.md. Branch sweep branch-route-sweep-46.md, terminal effects proposal branch-terminal-effects-48.md. Schema conventions schema-conventions-33.md. Promotion review promotion-review-34.md and promotion-packet-43.md, all eleven plus batch three promoted 2026-12-27. Python plan python-utility-plan-35.md. Codebase review codebase-review-36.md. Release release-0-2-41.md, release-0-3-44.md readiness, RELEASE.md 0.4 cut 2026-12-31, release-0-4-49.md changelog. Branch clock starts branch-clock-starts-51.md, modifier sensitivity modifier-sensitivity-52.md, human play packets human-play-packet-50.md, human-play-packet-two-53.md, human-play-packet-three-56.md, human-play-packet-four-59.md, and human-play-packet-five-61.md, and human-play-packet-six-64.md, three quest chain three-quest-chain-54.md, terminal effects preview terminal-effects-preview-55.md, terminal preview sweep terminal-preview-sweep-57.md, modifier 3 verification modifier-3-verification-58.md, quest graph coverage quest-graph-coverage-60.md, branch clean win audit branch-clean-win-audit-62.md, save slot round trip audit save-slot-round-trip-audit-63.md, save slot portable CLI audit save-slot-portable-cli-audit-65.md, four quest chain four-quest-chain-66.md, human play packet seven human-play-packet-seven-67.md, five quest chain five-quest-chain-68.md, armed conditional census armed-conditional-census-69.md, human play packet eight human-play-packet-eight-70.md, standing repeat pair chain standing-repeat-pair-chain-71.md, release 0.5 readiness release-0-5-72.md, human play packet nine human-play-packet-nine-72.md, resource conditional chain resource-conditional-chain-73.md, terminal effects census terminal-effects-census-74.md. Index index.md. Queue build-queue.md, human play packet ten human-play-packet-ten-75.md, fact conditional chain fact-conditional-chain-76.md, terminal preview chain refresh terminal-preview-chain-refresh-77.md.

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

CONTRACTS.md universal type template runtime contracts continuity rules. contract_validator.py mechanical gate zero errors corpus 253. Build at scale rubric plus contracts.

## Prompt chains, Dave 2026-12-25

PROMPT_CHAINS.md LangChain style templates graph chain actions contracts rubric. prompt_chain.py ten templates graph intake contract director mechanics faction npc validator repair renderer summarizer rubric commit.

## Parser expansion, Dave 2026-12-25

parser.py frontmatter body wiki links table rows hidden markers contract missing banned names rubric gate body words, folder summary, YAML error guard.

## Pydantic dataclasses, Dave 2026-12-25

models.py CorpusObject ExportFlags Event CampaignState Pydantic validation, RubricScore Branch dataclasses, activeQuest chain plan fields item 112. Corpus 253 models validate tests.
