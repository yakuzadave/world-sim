---
id: vantarum.intake.index
type: intake
name: Vantarum Intake Index
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/intake
---

# Vantarum Intake Index

Running ledger for the Voyage worldbuilding side chat. Dave sends documents in batches. Each batch gets an intake file before any expansion writing. Intake files are summaries and questions, not canon.

## Batches

- Batch 1, System folder first ten: system-intake-01.md. Export, agent operating notes, location, attribute, import, multi agent runtime, death, expansion, item, and combat settings.
- Batch 2, System folder next ten: system-intake-02.md. Other, tip, story starts, schema, skill, story, referee guide, sidecar commands, player quickstart, and name filter settings.
- Batch 3, four workflow canvases: canvas-intake-03.md. Authoring, import migration, runtime simulation, and heat toxicity expansion workflows, parsed from canvas JSON.
- Batch 4, Validation Settings and Validation Checklist: system-closeout-04.md. Duplicate and unresolved link policies, the deliberate wounds exception, and the pre session checklist.

Running total: twenty two System notes, all status ready, known true, bespoke export true, Voyage export false, plus four workflow canvases. System section complete.

- Proposal, system gap fill: system-gap-fill-proposal-05.md. Rebuild proposals at Dave's word, approved by Dave on 2026-12-25. Short binding version at adopted-system-defaults-07.md, with a generated canvas, Vantarum Adopted System Defaults.canvas, built and validated with PyJSONCanvas.
- Canvas tooling: PyJSONCanvas 1.0.2 adopted at Dave's suggestion, in a local venv with tools/canvas_report.py. All four workflow canvases validate, round trip cleanly, match raw JSON counts, and have zero orphan nodes. Report at canvas-report-06.md. Use PyJSONCanvas for canvas reading and writing from here on.
- Batch 5, nine ability examples: abilities-intake-08.md, plus Vantarum Abilities Examples.canvas built with PyJSONCanvas. Six ready and Voyage export true, three draft and bespoke only. Normalization proposal: split requirements into prerequisites, costs, and conditions, cooldown as scenes, bonus declared by effect kind, Read the Paint body as template.
- Batch 6, ten attribute examples: attributes-intake-09.md, plus Vantarum Attributes to Resources.canvas. Wounds and leadership notes still missing. Correction flagged: resource contributors are four, four, two, and two, not pairs. Formula amendment approved by Dave on 2026-12-25: maximum equals 4 plus average of contributors rounded down, preserving the approved track of 7, applied to adopted defaults.
- Batch 7, six resource examples: resources-intake-10.md, plus Vantarum Resources.canvas. Character resources base 4, gain 1 per level, authored recharge and rest multipliers. Pressure clocks heat and toxicity max 10, no passive recharge. Reconciliation approved by Dave on 2026-12-25 and applied to adopted defaults: authored base 4 as first term of adopted formula, clock thresholds rescaled to 3, 6, 10 with reset to 6, authored recovery rates govern, wounds restore only through treatment.
- Batch 8, nine skill examples: skills-intake-11.md, plus Vantarum Skills Examples.canvas. Two combat, seven utility with domain tags. Every ability skill reference now resolves. Flags: identical Use When boilerplate, startingItems empty everywhere, name and relationship conventions flip per type, Lie Low as the heat relief procedure needing a stated clock effect.
- Batch 9, seven trigger examples: triggers-intake-12.md, plus Vantarum Triggers Examples.canvas. Six ready, Quota Failure draft bespoke only and the template candidate. Script field is a mini domain language to compile through an allowlist, never eval. Flags: no threshold triggers yet for clock values 3, 6, and 10, recurring triggers need cooldowns, four faction IDs dangle until faction notes arrive.
- State of build review, 2026-12-25: state-of-build-13.md plus Vantarum Master State.canvas. Corpus assembled at corpus/01_Rules from 41 authored examples verbatim, audited with fmql and python-frontmatter, zero errors. Eight Muse gap fills added and promoted by Dave on 2026-12-25: six threshold triggers and wounds and leadership attributes, origin claude_draft, status ready. Corpus now 49 objects, 2 faction gaps remain.
- Batch 10, six region examples: regions-intake-14.md, plus Vantarum Regions Map.canvas placed by authored coordinates. Core four ready and known, Sintered Barrens ready unknown, Echo Helix Spire draft bespoke. Corpus now 55 objects, zero errors, 12 gap targets: eleven factions plus realm.vantarum_hive.
- Batch 11, one realm example: realm-intake-15.md. Vantarum Hive ready and known, minimal container schema. Corpus now 56 objects, zero errors, 11 gap targets, all factions.
- Batch 12, ten location examples: locations-intake-16.md, plus Vantarum Locations Map.canvas by authored coordinates. Two per region except Gravewater Sump with none. Eight ready, two draft in Echo Helix. Corpus now 66 objects, zero errors.
- World wiring build, 2026-12-25: world-wiring-17.md plus Vantarum Wired World.canvas. Two Gravewater locations and twelve routes with owner, toll, hazard, and clock, origin claude_draft, promoted by Dave on 2026-12-25. Six hidden fact chains mapped. Corpus now 80 objects, zero errors, eleven faction gaps.
- Gap register, 2026-12-25: gap-register-18.md. Tier 1 factions, items, traits, campaign state. Tier 2 NPCs, quests, sidecar, steward prompt, dashboards, folders 04 and 07. Tier 3 schema debt. Tier 4 proposals awaiting Dave.
- Batch 13, ten faction examples: factions-intake-19.md, plus Vantarum Factions Conflict Graph.canvas. Five major, five minor, Bone Dust draft. Nine of eleven referenced factions arrived, Municipal Enclosure and Helix Ascendants still missing, Chain Choir new. Corpus now 90 objects, zero errors, 16 gap targets: two factions, four base locations, ten leader NPCs.
- Naming audit, 2026-12-25: naming-audit-20.md. Dave direction to avoid generic placeholder words like neon, echo, null. Ban list, rename candidates, full rename with alias map recommended before campaign state exists.
- Rename applied, 2026-12-25: alias-map-21.md. Seventeen renames including gap targets, fourteen aliases on corpus notes, audit resolves aliases with collision errors, build script skips old IDs. Corpus 90 objects, zero errors, 16 gap targets under new names.
- Municipal Enclosure received and The Second Voices drafted, 2026-12-25: all twelve factions now present, six major and six minor. Municipal Enclosure major ready, base Toll Gate 17-Black, leader Marshal Drem, conflicts reciprocal with Chain Choir and Gravewater Kin. The Second Voices Muse draft, minor, known false, base Succession Archive Platform, leader Anselm Twice-Heard, promoted by Dave on 2026-12-25 to ready with Voyage and bespoke export true. Corpus 92 objects, zero errors, 17 gap targets: five base locations, twelve leader NPCs.
- Batch 14, ten NPC examples: npcs-intake-22.md. Folder 04 is NPCs. Nine ready, Grat Husk draft and template. Eight of twelve faction leaders now have notes, Regent Sol, Sable Venn, Toma Bone-Dust, Anselm Twice-Heard missing. Ilyra Helix-White new succession heir. Corpus 102 objects, zero errors, 10 gap targets.
- Batch 15, ten templates: templates-intake-23.md, stored in corpus/08_Templates, audit excludes templates. Dice model evidenced, 1d20 checks and combat, 1d6 oracle and encounter. Faction template Wants and NPC Personality and Goals dropped in examples. Campaign State thin against adopted design. Fleet template space residue, retire or reskin is Dave call. More templates coming.
- Batch 16, ten more templates: templates-intake-24.md, twenty templates total. Skill Check lacks difficulty that Saving Throw carries at default 10. Session template strongest runtime template, discoveredIds list. Seven of twenty templates space residue, reskin Shipyard and Species recommended, retire rest unless Dave wants vehicle combat.
- Templates created, 2026-12-25: templates-created-25.md. Sixteen new templates in authored format, Ability, Attribute, Resource, Trigger, Region, Route, Item, Trait, Quest, Character, Event, Debt, Table, Dockyard, Peoples, Rumor. Thirty six templates total, generator tools/make_templates.py.
- Hourly building schedule, 2026-12-25: build-queue.md with eighteen queued increments, items first, then traits, campaign state schema, check record, missing leaders and locations, faction wants, ability normalization, fact conversion, boilerplate, tables, quests, archetypes, playtest, validator, export compiler, schema conventions. Cron vantarum-hourly-building every hour, tracked item goal_e0abceb1c675, reports in this side chat, drafts never self promoted.

## Settled so far

- Vault is the source of truth. Voyage JSON is an export target.
- Frontmatter for structure, Markdown body for lore and GM guidance, hiddenInfo for secrets.
- Stable IDs for machines, wiki links for humans, relationships stored as a link plus an ID field.
- Event sourced campaign state. Agents propose, Python validates, only validated events commit.
- Four player resources: wounds, stamina, morale, focus.
- Quest recipe: client or pressure, location obstacle, two conflicting interests, a noncombat route, a lasting consequence.
- Story start construction: concrete place, immediate pressure, visible NPC, witnesses, a route besides fighting.
- Death returns with a changed cost instead of permadeath.
- Heat and toxicity stabilize before radiation or power become full resources.
- Workflows: daily authoring loop with five work modes, scratch first import migration with selective promotion, and a runtime turn loop where the Renderer runs after validation and commit.
- Context packets split visible facts from hidden facts allowed for GM agents.
- Heat and toxicity are pressure clocks with skills, abilities, triggers, traits, a faction, a region, and locations wired as one controlled expansion batch.
- Vault folders seen so far: 00_System, 01_Rules, 02_World, 03_Factions, 05_Player, 06_Campaigns, 08_Templates, 09_Exports, 99_Sidecar. Folders 04 and 07 not yet named.
- Validation policy: duplicate IDs, duplicate type and name pairs, and unresolved links are errors. Duplicate display names warn, with one recorded exception: wounds as both attribute and resource, deliberately.
- Dataview dashboards track draft and ready objects. Not yet received.

## Adopted defaults, approved 2026-12-25

Fact level hiddenInfo with discovery in campaign state. Event schema with validator reason codes and one repair attempt. Resource track 7 at starting attributes, severity ladder 1 to 3, NPC wounds as health divided by 12 rounded up. Heat and toxicity as visible ten segment clocks with thresholds at 3, 6, and 10, resetting to 6 after crisis. Damage families with explosive as delivery. Location route graph with distance as pressure. Quest recipe and story start construction as validator gates. Tips as narrator guidance with optional player surfacing. Full list in adopted-system-defaults-07.md.

## Open questions carried forward

1. Folders 04 and 07, to be confirmed by incoming sections.
2. Sidecar internals: seed, index, and current validation rules in code.
3. Playtest evidence from the Toll Trouble slice, which can retune adopted numbers.

## Referenced, awaiting batches

AGENTS.md and the vault steward prompt, sidecar README and code and tests, Dataview dashboards, resource notes, Campaign State and event templates, attribute notes, starting item notes, skill notes, region and location notes, faction and NPC notes, and expansion entities.

- Items starting kit drafted 2026-12-25: seven draft items, patchwork flak, stub revolver, filter canister, medicae patch, ammo handful, work lamp, scrip, corpus 109 objects zero errors, awaiting Dave promotion.

- Items intake, 2026-12-25: items-intake-26.md. Three authored items, Breath Mask, Shock Maul, Punch-Card Relay Key, cost band effects itemType rarity schema, seven draft kit items normalized to it, corpus 112 objects zero errors.

- Traits intake, 2026-12-25: traits-intake-27.md. Ten authored traits, six ready four draft, corpus 122 objects zero errors. Helix Cultist rename candidate flagged, queue item 2 reduces to low and high attribute traits.

- Traits improved 2026-12-25 at Dave go ahead: Helix Cultist renamed Second Voice Raised with alias, Quota Runner requirement Overwatch changed to Savvy Trader, Play Texture added to nine traits, corpus 122 objects zero errors, 18 aliases.

- Python dice and oracle tooling, 2026-12-25: tools/vantarum_dice.py on general dice.py, check and save with margin severity, clock advance thresholds, oracle table markdown parsing, event record wrapper, six tests passing. Sample Redmarket Rumor Table draft, corpus 123 objects zero errors.

- Validator extended 2026-12-25: ban list names, parallel array lengths, quest recipe gate, table row count, boilerplate detection, one-way conflicts, empty fields census. Findings: four boilerplate lines, faction methods x11, NPC at table x9, region texture x4. Five one-way conflicts. Empty areas 12, startingItems 9, imageUrl 6. Zero errors, zero warnings.

- Vantarum Build Queue space live 2026-12-25, slug vantarum-build-queue. Actions update_progress, set_queue_item, add_log_entry, add_decision, set_decision, get_state verified by read-back. Hourly cron updates space each run.

- Promotion items worked 2026-12-25 at Dave direction: seven items and four traits promoted ready, six space templates archived under corpus/08_Templates/archive, corpus 123 objects 113 ready 10 draft zero errors, space decisions resolved.

- Attribute traits proposal 2026-12-25: attribute-traits-28.md, twelve low and high traits, point cost rule proposal, awaiting Dave promotion.

- Campaign state schema proposal 2026-12-25: campaign-state-schema-29.md, clocks fact IDs standing debts triggers resources event head, awaiting Dave approval.

- Check Record and Scene Packet templates created 2026-12-25, unified check kind difficulty margin severity consequence clock changes, scene packet visible against hidden fact IDs.

- Missing leaders drafted 2026-12-25: Regent Sol, Sable Venn, Toma Bone-Dust, Anselm Twice-Heard, corpus 127 objects zero errors, six location gaps remain.

- Missing base locations drafted 2026-12-25: Chain Choir House, Gravewater Lock, Ash Sieve Yard, Black Switch Yard, Toll Gate 17-Black, Furnace Wage Guard. Corpus 133 objects, zero errors, zero reference gaps.

- Faction wants and methods done 2026-12-25: wants, sells, escalation fields on twelve factions, Methods boilerplate x11 replaced, boilerplate lines down to two.

- NPC demand tell cannot-lose done 2026-12-25: fields on ten authored NPCs, leaders already carried them, boilerplate lines down to one region texture line.

- Ability normalization done 2026-12-25: prerequisites, costs, conditions split, timing, target, effectKind, cooldownScenes on nine abilities, Heat Dump clock prevention, Seed the Market Lie rumor.

- Python usage improved 2026-12-25: tools/corpus_query.py list show scene search, scene packet hides hiddenInfo as count only, dice tests six passing, fmql template warning noted.

- Warnings acted on 2026-12-25: Templater fields quoted in 38 templates, Session YAML fixed, fmql clean scoped, region texture boilerplate replaced, boilerplate lines zero.

- Headless Obsidian research 2026-12-25: headless-obsidian-30.md, CLI needs running app, obsidian-headless sync only, Electron headless possible, Python Templater subset renderer built and verified.

- Templater Python equivalent 2026-12-25: tools/templater_py.py implements tp.date, tp.file, tp.frontmatter, tp.system.prompt via variables, tp.user registry, execution blocks tR, concatenation. No Obsidian, no arbitrary JavaScript.

- Git repository initialized locally 2026-12-25, commit 21b8770, 240 files. GitHub create_repository returned 403 resource not accessible by integration, Dave to create yakuzadave/vantarum private then select in Muse GitHub App.

- Merged into yakuzadave/world-sim main 2026-12-25 at Dave direction, commit 60db71c1b079d50485fdcdd31b9484f72dab6f9f, 239 files mapped into vault folders, NPCs under 04_Characters/NPCs, tools under 99_Sidecar/rebuild_tools, synthesis under 00_System/Rebuild.

- Dave confirmed 2026-12-25 world-sim main is primary head, organize and improve as needed.

- Fact level conversion done 2026-12-25: 51 hiddenFacts objects with stable IDs, seven chains in fact-chains-31.md, corpus zero errors.

- Boilerplate replacement done 2026-12-25: nine skill Use When lines specific with failure complications, six core location Scene Pressures specific, boilerplate zero.

- Tables done 2026-12-25: Furnace Belt Encounter, Gravewater Toll, Spireline Rumor draft tables, oracle verified, corpus 136 objects zero errors.

- Quests done 2026-12-25: Furnace Negligence, Bribery Ledger, Forged Debts draft quests, recipe gate passes, corpus 139 objects zero errors.

- Python scripts added 2026-12-25: export_compiler.py, push_world_sim.py, character_check.py. Export runtime 139, voyage 113, barred 26. Character check point buy resources traits verified.

- Archetypes done 2026-12-25: Ash Runner, Rogue Medic, Guild Apprentice, Municipal Enforcer, Scavenger, Failed Noble draft archetypes with kits, corpus 145 objects zero errors.

- Playtest slice done 2026-12-25: Countinghouse debt simulated, hidden leak rejected repaired, heat threshold fired, rest recovery applied, criteria pass.

- Schema conventions done 2026-12-25: schema-conventions-33.md, all eighteen queue items done, corpus 145 objects zero errors.
- Promotion review drafted 2026-12-25: promotion-review-34.md, recommend group 23 objects, hold group 9 objects, awaiting Dave decision.
- Phase 2 queue added 2026-12-25 at Dave direction: items 19 to 36, promotion, attribute traits, campaign state, areas, factions, story people, archetypes, tables, quests, routes, triggers, Python runtime, export, canvases, world-sim reconciliation, playtest two.

- Promotion executed 2026-12-25 at Dave direction: 23 objects ready, corpus 136 ready 9 draft, voyage export 136, barred 9.

- Attribute traits corpus done 2026-12-25: 24 draft low and high traits, corpus 169 objects zero errors.
- Python utility plan drafted 2026-12-25: python-utility-plan-35.md, seventeen scripts in four tiers, build order runtime validator first.
- Runtime validator implemented 2026-12-25: tools/runtime_validator.py, four tests passing, hidden leak, clock reason, thresholds, crisis reset fiction.
- Campaign state implemented 2026-12-25: tools/campaign_state.py, validated events only, crisis reset 6, fact promotion clears suspected, four tests passing.
- Promote script implemented 2026-12-25: tools/promote.py dry run verified, missing IDs reported, already ready detected.
- New object script implemented 2026-12-25: tools/new_object.py, template render dry run verified faction.test_faction, duplicate guard.
- Schema lint implemented 2026-12-25: tools/schema_lint.py, 169 objects zero errors, empty census areas leading.
- Route graph implemented 2026-12-25: tools/route_graph.py, 18 locations 12 routes total distance 29, seven isolated locations including six base locations and Sluice Shrine, routes needed.
- Isolated locations connected 2026-12-25: seven draft routes, route graph isolated zero unreachable zero, corpus 176 objects.
- Scene director implemented 2026-12-25: tools/scene_director.py deterministic seed, faction move, NPC demand, clock pressure proposals, hidden count only.
- Session runner implemented 2026-12-25: tools/session_runner.py scene check event rest summary, seed 7 check total 16 margin plus 6, recommended Python build order complete.

- Campaign state template aligned 2026-12-25: clocks, fact IDs, standing, debts, triggers, resources, last event ID, render verified.

- Location areas done 2026-12-25: six core locations three areas each, empty areas census 18 to 12.

- Skill startingItems done 2026-12-25: grant applied nine skills, Medicae patch, Chem Resilience filter, census cleared.

- Faction reciprocity done 2026-12-25: Helix, White Tile, Free Coil counter conflicts added, one-way conflicts zero.

- Missing story people done 2026-12-25: Brakk Helix-Low, Vexa Morrowglass, Mire-Anka, Auditor Sella Vane draft NPCs.

- Remaining archetypes done 2026-12-25: Ganger, Tech Heretic, Prophet, Hired Gun, Pit Fighter, Data Clerk, Underhive Nobody.

- Tables completion done 2026-12-25: Sintered Barrens Encounter, Brownout Spire Rumor, Redmarket Encounter draft tables.

- Quest expansion done 2026-12-25: Succession Voices, Managed Water, Privilege Bypass draft quests.
- Standing directive recorded 2026-12-25 at Dave direction: queue exhaustion triggers planning session, new self improvement tasks assigned, work continues.

- Trigger cooldowns done 2026-12-25: thirteen triggers cooldown 2 scenes, condition kinds, threshold triggers armed by default.
- Codebase review 2026-12-25: codebase-review-36.md, tools 36 files 2873 lines, phase 3 items 37 to 50 assigned, item 32 marked done.
- Plan touchstone saved 2026-12-25 at Dave direction: PLAN.md story engine goal, architecture, standing rules, open tasks, roadmap milestones.
- Scene director finished 2026-12-25: item 32 done, sorted deterministic faction moves and NPC demands, armed threshold trigger proposals highest met per clock, clock range validation, hidden facts count only with leak test, six new tests, twenty tool tests passing. Corpus 193 objects, 136 ready, 57 draft, zero errors, zero warnings, 116 references resolved. Finding queued as item 51, renumbered from 37 to avoid the Phase 3 queue collision: all twelve factions share one identical escalation line, audit boilerplate detector misses repeated frontmatter values. Style lint flags only argparse flag code tokens, same pattern in fifteen existing tools.

- Export hardening done 2026-12-25: stable ID ordering, export_diff.py draft hidden leak alarm zero, voyage 136 runtime 193.

- Canvas refresh done 2026-12-25: renamed labels across seven canvases, validation passed, zero orphans.
- World-sim push 2026-12-25: main a6102912246a776efafdae940612ec32ed34e3d1, 321 files staged, item 32 scene director snapshot.
- Turn strategy adjusted 2026-12-25 at Dave direction: planning step each turn plus larger execution bundle, recorded in PLAN.md.

- Bundle 2026-12-25: turn strategy in PLAN.md, world-sim reconciliation, Toll Trouble playtest two, shared corpus loader, items 35 36 37 done.

- Delegation layer 2026-12-25: batch_runner, queue_manager, report_generator, faction escalation specific, tests and tools README, items 38 39 51 done.
- Subagent prompt library saved 2026-12-25 at Dave direction: SUBAGENT_PROMPTS.md eight templates, orchestration rules in PLAN.md.

- Bundle 2026-12-25: build guard, promotion review two recommend 48 hold 9, areas completion, items 40 41 42 done.

- Agent entry point 2026-12-25 at Dave direction: AGENTS.md breadcrumbs read order PLAN SUBAGENT_PROMPTS index queue defaults alias tools, staged root world-sim.

- Bundle 2026-12-25: character sheet, oracle deck body rows, balance report, items 43 44 45 done.

- Orchestration Python 2026-12-25: orchestrator.py bundle and subagent prompts, name lint zero banned, rename dry run, intake batch, items 46 47 48 done.

- Dice story routing 2026-12-25: story_router conditional branches, trigger engine, multi scene runner, items 49 50 done, queue phase 3 complete.

- Acceptance rubric 2026-12-25 at Dave direction: RUBRIC.md universal gates component rubrics story alignment, rubric_scorer.py.

- Data contracts 2026-12-25 at Dave direction: CONTRACTS.md universal type template runtime, contract_validator zero errors.

- Prompt chains 2026-12-25 at Dave direction: PROMPT_CHAINS.md ten templates graph actions, prompt_chain.py verified director render.
- Parser expansion 2026-12-25 at Dave direction: parser.py contracts rubric table links hidden, corpus files 236 gate pass 224 templates included.
- Engine tests 2026-12-25: test_engine.py corpus contracts rubric parser prompt chain router trigger indexes orchestrator, 32 tests OK, template parser gate failures are Templater syntax expected.
- Quality scores 2026-12-25 at Dave direction: quality_score.py lint score 83, coverage 50 percent tested tools 27 of 54, improvement areas template parser, untested tools, empty fields.
- Template parser failures addressed 2026-12-25: parser template mode Templater syntax, templates 43 gate pass 43, lint score 100, coverage 50 percent.
- Coverage improved 2026-12-25: test_coverage imports all modules session runner functional, coverage 100 percent tested tools 54 of 54, lint 100, ideal 80 exceeded import level.
- Pydantic dataclasses 2026-12-25 at Dave direction: models.py contracts events campaign rubric branch, corpus models validate, requirements pinned.

- Work slice 2026-12-25: empty cleanup, campaign persistence, agent packets, tests run failures addressed, items 56 58 59 done.

- Sidecar merge playtest arcs 2026-12-25: merge map, three quest arcs rubric, Voyage round trip export diff, items 57 60 61 done phase 4 complete.

- Promotions approved 2026-12-25 Dave: 48 promoted, corpus ready 184 draft 9, Voyage export 184.
- Remaining nine promoted 2026-12-25 Dave: corpus ready 193 draft 0 Voyage export 193.

- Quest branch graphs done 2026-12-25: item 63, six draft graphs bribery ledger, forged debts, furnace negligence, managed water, privilege bypass, succession voices in corpus/06_Campaigns/QuestBranches, each strong success success failure plus conditional clock fact standing or resource branch, tools/quest_branches.py validates structure and routes seed 7 to terminals, three tests passing. Draft bespoke only, awaiting Dave promotion. Corpus 193 objects ready 193 draft 0, branch graphs are data files outside corpus count.
- World-sim push open line 2026-12-25: item 63 push attempted twice, service restarted both times, verified head still dd6cd1a40d18cee4fa8baa3d186c3569d84eef7e, push did not land. Local commit cd41ec0 holds item 63 plus remaining nine promotion state. Carry as one open line, next run pushes snapshot.
- Functional coverage depth done 2026-12-25: item 64, tools/test_functional_depth.py nine tests, eleven canvas makers validated orphan free, export hidden strip and draft bar, promote temp corpus dry and real, templater subset, agent_packet and campaign_persistence. Coverage 58 of 58 tools 100 percent, lint 100, suite 51 passing, corpus 193 ready zero errors zero warnings 116 references.
- World-sim push 2026-12-25: main 9af0ce64008fe10ce5f8f37e472bb61205c551e0, 375 files, items 63 and 64 snapshot, push open line closed.
- Empty faction fields cleanup done 2026-12-25: item 65, empty faction and factionId removed from Ammo Handful and Stub Revolver, schema lint paired field guard with six tests, suite 57 passing, empty census requirements 1 intentional, corpus 193 ready zero errors zero warnings 116 references.
- World-sim push 2026-12-25: main e941986b63eff11c093f96c369f8468236ddf819, 376 files, item 65 snapshot.
- Agent runtime loop done 2026-12-25: item 66, tools/agent_runtime.py prompt chain graph loop intake contract director mechanics faction npc validator repair renderer summarizer rubric commit next_scene, injectable handlers, one repair attempt for hidden leaks and missing clock reasons, one revise loop, step limit, JSONL execution log with prompt hashes and hidden counts only. Seven tests, suite 64 passing, coverage 59 of 59, lint 100, corpus 193 ready zero errors zero warnings 116 references.
- World-sim push 2026-12-25: main 47b7a5edb6e725cd4084539dfc11a33a8162eacf, 378 files, item 66 snapshot. First attempt interrupted by service restart, verified head still item 65 before retry.

- Bundle 2026-12-25: save slots, content rubric, Voyage import export diff, release 0.1, items 67 68 69 70 done phase 5 complete.

- Content expansion batch two done 2026-12-25 hourly run: item 72, three draft items and two draft abilities, rubric 2.8 each, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references, style lint clean, awaiting Dave promotion. Item 71 quest branch promotion remains Dave call, asked with item 63 and not re-asked.
- World-sim push open line 2026-12-25: item 72 push attempted twice, service restarted both times, verified head still 90a5df120258a863176e36a9ae4c71e2fe9cbc6e Release 0.1 phase 5 complete, push did not land. Local commit eca09b2 holds item 72. Carry as one open line, next run pushes snapshot.
- Agent runtime live loop done 2026-12-25 hourly run: item 73, tools/live_loop.py chains scene specs through agent_runtime on committed state only, derived seed per scene, stops on first non commit, combined JSONL log, state save and resume. Validator repair proven mid loop, hidden truth absent from result and log. Eight tests, coverage 61 of 61 tools, lint 100, suite 72 passing after four stale item 72 count assertions updated. Corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. Five item 72 drafts and item 71 quest branch graphs still await Dave promotion, not re-asked.
- World-sim push open line 2026-12-25: item 73 push attempted twice, service restarted both times, verified head still 90a5df120258a863176e36a9ae4c71e2fe9cbc6e, push did not land. Local commit 8330b27 holds items 72 and 73. Carry as one open line, next run pushes snapshot.
- Save slot UI space integration done 2026-12-26 hourly run: item 74, tools/save_slot_ui.py summaries with suspected facts as count only, slot name guard in save_slots.py, Build Queue space Save slots section plus set_save_slots action, slot1 synced heat 2 toxicity 0. Six tests, suite 78 passing, coverage 62 of 62, lint 100, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. Item 71 quest branch graphs and five item 72 drafts still await Dave promotion, not re-asked. Next item 75 release 0.2 changelog.
- World-sim push 2026-12-26: main ea16f2a92580ad3e9f089e20216cb4229114bf3c, 389 files, items 72, 73, and 74 snapshot, push open line closed.
- Release 0.2 done 2026-12-26 hourly run: item 75, release-0-2-41.md changelog and migration notes against release 0.1 commit 046a407, RELEASE.md updated to 0.2. Corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references, suite 78 passing, coverage 62 of 62, lint 100, export runtime 198 voyage 193 barred 5 zero leaks. No schema or dependency changes, slot name guard only behavior break. Phase 7 planning appended items 76 to 83, next item 76 quality score stale improvement areas. Item 71 quest branch graphs and five item 72 drafts still await Dave promotion, not re-asked.
- World-sim push 2026-12-26: main 87eab0392e21f6b24b93e362892e91073bcdb8c1, 390 files, item 75 release 0.2 and phase 7 queue snapshot.
- Quality improvement areas derived live 2026-12-26 hourly run: item 76, tools/quality_score.py improvement_areas one area per failing live check, contract, schema, rubric, parser gate, untested tools, empty census past one intentional requirements field. Live list empty, score 100, parser 241 of 241, coverage 62 of 62. Three tests, suite 81 passing, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. Item 71 quest branch graphs and five item 72 drafts still await Dave promotion, not re-asked. Next item 77 PLAN current state refresh.
- World-sim push 2026-12-26: main 4170e41edd638cd1504db6ccd14be2274e62c845, 390 files, item 76 quality improvement areas snapshot.
- PLAN current state refresh done 2026-12-26 hourly run: item 77, PLAN.md updated to corpus 198 objects 193 ready 5 draft, tools 62, suite 81, coverage 62 of 62, lint 100, parser 241 of 241, release 0.2, phase 7 queue, architecture layers for agent runtime live loop save slots quality, milestones rescored, schema stamp and live model caller remaining proof. Style lint clean, corpus zero errors zero warnings 116 references. Item 71 quest branch graphs and five item 72 drafts still await Dave promotion, not re-asked. Next item 78 Build Queue space queue sync past item 18.
- World-sim push 2026-12-26: main 177ccb4285ff4e0c59c70a1c02b6421379053b52, 390 files, item 77 PLAN refresh snapshot. First attempt interrupted by service restart, verified head still item 76 before retry.
- Build Queue space queue sync done 2026-12-26 hourly run: item 78, set_queue_item upsert in vantarum-build-queue space, items 19 to 83 backfilled, 59 done, item 71 blocked, items 79 to 83 open, read back verified. tools/queue_sync.py payload parser with duplicate dedupe and missing check, four tests, suite 85 passing, coverage 63 of 63, lint 100, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. Item 71 quest branch graphs and five item 72 drafts still await Dave promotion, not re-asked. Next item 79 live loop playtest transcript.
- World-sim push 2026-12-26: main 3108e2e0da4eed8cbdfa33e7d7da639d95ba5a92, 392 files, item 78 Build Queue space queue sync snapshot.
- Live loop playtest transcript done 2026-12-26 hourly run: item 79, playtest-live-loop-42.md draft bespoke transcript and tools/playtest_transcript.py, three seed 7 scenes committed, scene two hidden leak and reasonless heat delta rejected repaired once committed withheld, truth absent asserted, rubric 2.71 accept narration 1 by design, five tests suite 90 passing coverage 64 of 64 lint 100, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. Item 71 quest branch graphs, five item 72 drafts, and this transcript still await Dave promotion, not re-asked. Next item 80 export schema version stamp.
- World-sim push 2026-12-26: main 4e91e5ee6f0de3afea559c6b512f2867d776eab4, 395 files, item 79 live loop playtest transcript snapshot.
- Export schema version stamp done 2026-12-26 hourly run: item 80, SCHEMA_VERSION 1 on runtime bundle, Voyage export, and export report, generated counts total byType byStatus, export_diff drift alarms for missing stale mismatched stamps and count drift with nonzero exit. Nine tests, suite 99 passing, coverage 64 of 64, lint 100, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references, export runtime 198 voyage 193 barred 5 zero leaks zero drift. Item 71 quest branch graphs, five item 72 drafts, and item 79 transcript still await Dave promotion, not re-asked. Next item 81 save slot lifecycle actions.
- World-sim push 2026-12-26: main baea9f15f43a8a3840e8f0b2c03386eac40d9e7f, 396 files, item 80 export schema version stamp snapshot.
- Save slot lifecycle actions done 2026-12-26 hourly run: item 81, rename copy delete helpers behind the name guard with overwrite refusal, lifecycle_payload UI refresh and CLI, eight tests suite 107 passing coverage 64 of 64 lint 100, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. No lifecycle space write added, per queue note. Item 71 quest branch graphs, five item 72 drafts, and item 79 transcript still await Dave promotion, not re-asked. Next item 82 draft promotion packet refresh.
- World-sim push 2026-12-26: main fce6671e20c4051c5f1f32099a3d698140e0ff03, 397 files, item 81 save slot lifecycle snapshot.
- Draft promotion packet refresh done 2026-12-26 hourly run: item 82, promotion-packet-43.md. Five batch two drafts rubric 2.8 each, promote dry run clean, voyage export 193 to 198 and barred 5 to 0 if promoted. Six quest branch graphs zero validation errors, seed 7 costly_win, but validator hard requires draft status and promote.py is markdown only, so graphs need tooling plus export decision before promotion. Options A to D drafted, A recommended, Dave asked once. Corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. Next item 83 release 0.3 readiness review.
- World-sim push 2026-12-26: main 59b1a6e0673a9601d1fe6ec776e011bee025dc3d, 398 files, item 82 promotion packet snapshot. First attempt interrupted by service restart, verified head still item 81 before retry.
- Release 0.3 readiness review done 2026-12-26 hourly run: item 83, release-0-3-44.md readiness review and changelog draft against release 0.2 commit e50fdd6, delta 18 files 1169 insertions 72 deletions. Verdict ready to cut on Dave word, no technical blocker, drafts export barred so open promotion decision does not block, RELEASE.md still 0.2 until Dave approves. Verified corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references, schema lint zero, suite 107 passing, coverage 64 of 64, lint 100, parser 241 of 241, improvement areas empty, export schema version 1 runtime 198 voyage 193 barred 5 zero leaks zero drift, route graph isolated zero, six quest graphs zero errors. Phase 8 queue appended items 84 to 91, next item 84 PLAN refresh. Item 71 and item 82 promotion decision still awaits Dave, asked once, not re-asked.
- World-sim push open line 2026-12-26: item 83 push attempted twice, service restarted both times, verified head still 59b1a6e0673a9601d1fe6ec776e011bee025dc3d, push did not land. Local commit 88c7af0 holds item 83. Carry as one open line, next run pushes snapshot.
- PLAN refresh post 0.3 review done 2026-12-26 hourly run: item 84, PLAN.md current state tools 64, 20 test files, suite 107 passing verified live, coverage 64 of 64, lint 100, parser 241 of 241, improvement areas empty, release 0.2 cut and 0.3 readiness verdict with cut queued item 91, phase 8 queue items 84 to 91, architecture layers for save slot lifecycle, playtest transcript, export schema stamp and drift alarm, queue_sync, milestones rescored with export met and live model caller item 86 plus graph export item 89 as remaining proof. Corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references, export runtime 198 voyage 193 barred 5 zero leaks zero drift. Item 71 and item 82 promotion decision, item 79 transcript, and release 0.3 cut still await Dave, asked once, not re-asked. Next item 85 quest branch graph promotion tooling.
- World-sim push open line 2026-12-26: items 83 and 84 push attempted twice, service restarted both times, verified head still 59b1a6e0673a9601d1fe6ec776e011bee025dc3d at item 82, push did not land. Local commit 403d882 holds item 84 on top of item 83. Carry as one open line, next run pushes snapshot.
- Quest branch graph promotion tooling done 2026-12-27 hourly run: item 85, six graphs gain quest_branch ids distinct from parent quest ids, tools/quest_branches.py validator accepts ready graphs with promoted date and export voyage and bespoke both true and errors on draft voyage export, ready without promoted date, unknown status, and id mismatch, tools/promote.py promotes JSON graphs by quest_branch id, dry run on all six real graphs verified with hashes unchanged, real promotion exercised only on a temp corpus. Export inclusion named for item 89 bundle work, compiler does not include graphs yet. All six graphs stay draft bespoke only origin claude_draft until Dave promotes, item 71 and item 82 decision still his, asked once, not re-asked. Three tests added in tools/test_quest_branches.py, suite 110 passing, coverage 64 of 64, lint 100, corpus 198 objects 193 ready 5 draft zero errors zero warnings 116 references. Next item 86 live model caller adapter.
- World-sim push open line 2026-12-27: items 83 to 85 push attempted twice, service restarted both times, verified head still 59b1a6e0673a9601d1fe6ec776e011bee025dc3d at item 82, push did not land. Local commit 2a63e9a holds item 85 on top of items 83 and 84. Carry as one open line, next run pushes snapshot before item 86.

- Promotions 2026-12-27 Dave approved all eleven, five objects six quest graphs ready, corpus 198 ready export voyage 198 barred 0.

- Push batching 2026-12-27 Dave directed batch GitHub pushes, hourly cron updated push every six increments or 24 hours or promotion release explicit request.

- Live model caller adapter done 2026-12-27 hourly run: item 86, tools/model_caller.py injectable transport handlers for director faction npc renderer summarizer rubric, RecordedFakeTransport recorded responses only in tests, hidden fact guard scans outbound prompt and inbound reply, sanitize drops hidden fields keeps count, external call refused without Dave approval, leaked prose withheld in handler, call ledger node and prompt hash only. Item 71 marked done, Dave promoted all eleven 2026-12-27. Eight tests suite 118 passing, three stale post promotion assertions fixed, coverage 65 of 65, lint 100, corpus 198 ready zero errors zero warnings 116 references. Next item 87 content expansion batch three. Push batched per Dave 2026-12-27, local commit only this run.
- Content expansion batch three done 2026-12-27 hourly run: item 87, five draft objects from census gaps, Maul Work skill for weapon_skill, Keep Your Count skill for willpower, Hook the Guard ability, Gravewater Rumor Table, The Unweighed Ash quest, rubric 2.8 each, corpus 203 objects 198 ready 5 draft zero errors zero warnings 118 references, style lint clean, six stale count assertions updated including item 71 no longer blocked. Draft bespoke only origin claude_draft, awaiting Dave promotion, asked once in run report. Next item 88 save slot lifecycle space actions. Push batched per Dave 2026-12-27, local commit only this run.
- Save slot lifecycle space actions done 2026-12-27 hourly run: item 88, tools/save_slot_space.py validated lifecycle payloads, name guard, suspected IDs rejected pre write, read back verification, live slot1 copy rename delete cycle through set_save_slots ending slot1 only suspectedCount 0. Eight tests suite 126 passing coverage 66 of 66 lint 100, corpus 203 objects 198 ready 5 draft zero errors zero warnings 118 references. Batch three drafts await Dave promotion, asked once, not re-asked. Next item 89 quest branch graphs in export bundle. Push batched per Dave 2026-12-27, local commit only this run.

- Promotions 2026-12-27 Dave promoted batch three five, corpus 203 ready.
- Quest branch graphs in export bundle done 2026-12-27 hourly run: item 89, runtime bundle carries six graphs with status, Voyage ready voyage graphs only origin and promoted stripped, draft graphs barred and named, SCHEMA_VERSION 2, export_diff graph count and draft leak drift alarm, eleven tests suite 137 passing coverage 66 of 66 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references, export runtime 203 voyage 203 questBranches 6 and 6 barred 0 zero leaks zero drift. Next item 90 playtest transcript two quest branch path.
- World-sim push 2026-12-27: main 9dc04f0d92e8d598e02f343426df830dcf2d2a5e, 409 files, items 83 to 89 plus eleven and batch three promotions snapshot, batched push per Dave 2026-12-27.

- Release 0.3 cut 2026-12-27 Dave approved, corpus 203 ready schema version 2 graphs 6.
- Playtest transcript two done 2026-12-27 hourly run: item 90, playtest-quest-branch-45.md draft and tools/playtest_transcript_two.py, bribery ledger seed 7 locker_swap success roll 14 margin plus 2 to costly_win, three live loop scenes committed, scene two leak and reasonless heat repaired once withheld, truth absent asserted, rubric 2.75 narration 1, seven tests suite 144 passing coverage 67 of 67 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Transcript draft bespoke only awaiting Dave promotion, asked once. Phase 8 exhausted, planning session appended phase 9 items 92 to 99, next item 92 PLAN refresh. Push batched, local commit only, release 0.3 push was last world-sim snapshot.
- PLAN refresh post 0.3 done 2026-12-27 hourly run: item 92, PLAN.md current state corpus 203 ready zero draft, tools 67 suite 144 verified live coverage 67 of 67 lint 100 parser 246 of 246, schema version 2 graphs 6 and 6, release 0.3 cut, phase 9 queue, push batching 1 unpushed carried in, milestones rescored live external model call and human play remaining proof. Corpus zero errors zero warnings 118 references, style lint clean. Transcripts 42 and 45 await Dave promotion, asked once, not re-asked. Next item 93 Unweighed Ash branch graph. Push batched, local commit only.
- Unweighed Ash branch graph done 2026-12-27 hourly run: item 93, seventh quest graph draft bespoke only origin claude_draft, reweigh_row check, toxicity failure, Bone Dust standing conditional escalation, seed 7 costly_win, validator zero errors, export questBranches runtime 7 voyage 6 barred 1 zero leaks zero drift, suite 146 passing coverage 67 of 67 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Awaiting Dave promotion, asked once. Next item 94 branch route diversity sweep. Push batched, local commit only.
- Branch route diversity sweep done 2026-12-27 hourly run: item 94, tools/branch_sweep.py seeds 0 to 999 baseline and armed across seven graphs, branch-route-sweep-46.md draft bespoke only origin claude_draft. clean_win unreachable in forged_debts and privilege_bypass, modifier 2 difficulty 13 margin cap 9 below strong band 10, fix proposal awaiting Dave. Escalation baseline only privilege_bypass, armed full failure share all graphs. Ten tests suite 156 passing coverage 68 of 68 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Next item 95 router events into live loop. Push batched, local commit only.
- Router events into live loop done 2026-12-27 hourly run: item 95, tools/router_loop.py converts story_router proposed events to live_loop scenes in code instead of hand derived specs, branch clock folded into the check event with setback note as reason, crisis reset delta carries climb to 10, terminal scene from graph text, conditional kind only on terminal action, unknown kinds and orphan clock changes raise. Commit path asserted: all seven graphs commit at seed 7, failure clock lands once, privilege bypass heat 2 failure crosses threshold 3 to escalation, zero repairs, event log exact, final clocks match router. Ten tests suite 166 passing coverage 69 of 69 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Next item 96 recorded transport playtest. Push batched, local commit only.
- Recorded transport playtest done 2026-12-27 hourly run: item 96, tools/playtest_recorded_transport.py, three seed 7 scenes through live loop with renderer and summarizer handlers on RecordedFakeTransport, director faction NPC deterministic, zero external calls, six model calls ledger hash only. Narration rescored 1 to 2 capped, rubric 2.88 accept, inbound leak rejected and external refusal asserted, truth absent from prompts log state transcript. Seven tests suite 173 passing coverage 70 of 70 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Transcript playtest-recorded-transport-47.md draft bespoke only awaiting Dave promotion, asked once. Next item 97 branch terminal state effects proposal. Sixth unpushed increment, batched world-sim push this run.
- World-sim push open line 2026-12-27: items 90 to 96 batched push attempted twice, service restarted both times, verified head still ffeef0deaab1afe353424c17244c2392460165ea Release 0.3 cut, push did not land. Local commit ffd0fa9 holds item 96. Carry as one open line, next run pushes snapshot.
- Branch terminal state effects proposal done 2026-12-28 hourly run: item 97, branch-terminal-effects-48.md draft bespoke only origin claude_draft, tools/terminal_effects.py proposed clock standing debt fact effects for 21 terminals across seven graphs, runtime delta kinds reused, bounds and corpus reference validation, dry run 21 of 21 committed at baseline heat 2 toxicity 2, graph files untouched, clock relief clamp recommended as open rule. Seven tests suite 180 passing coverage 71 of 71 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Awaiting Dave approval, asked once. Next item 98 quest branch canvas. Push batched, seventh unpushed increment, batched world-sim push this run.
- World-sim push open line 2026-12-28: items 90 to 97 batched push attempted twice, service restarted both times, verified head still ffeef0deaab1afe353424c17244c2392460165ea Release 0.3 cut, push did not land. Local commit 2ebe992 holds item 97. Carry as one open line, next run pushes snapshot before item 98.
- Quest branch canvas done 2026-12-28 hourly run: item 98, tools/make_quest_branches_canvas.py generates Vantarum Quest Branches.canvas from seven graph JSON files, 43 nodes 42 edges, header check setback three terminals per graph, conditional and clock edge labels, draft graph labeled draft, validation passed round trip ok orphan nodes zero. Six tests suite 186 passing coverage 72 of 72 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Next item 99 release 0.4 readiness review. Push batched, eighth unpushed increment, batched world-sim push this run.
- World-sim push 2026-12-28: main 42abfe7729e1173b12790143120fe27b5052f421, 427 files, items 90 to 98 snapshot, batched push per Dave 2026-12-27, push open line closed.
- Release 0.4 readiness review done 2026-12-28 hourly run: item 99, release-0-4-49.md draft bespoke only origin claude_draft, verdict ready to cut on Dave word, delta since 0.3 is 24 files 2768 insertions items 90 to 98, verified corpus 203 ready zero errors zero warnings 118 references, suite 186 passing coverage 72 of 72 quality 100 parser 246 of 246, export schema version 2 runtime 203 voyage 203 questBranches 7 and 6 barred 1 zero leaks zero drift, RELEASE.md still 0.3. Phase 9 exhausted, planning session appended phase 10 items 100 to 107, next item 100 PLAN refresh. Cut asked once. Push batched, local commit only, first unpushed increment since world-sim 42abfe77.
- PLAN refresh post 0.4 review done 2026-12-28 hourly run: item 100, PLAN.md current state corpus 203 ready, tools 72 suite 186 coverage 72 of 72 quality 100 parser 246 of 246, schema version 2 questBranches 7 and 6 barred 1, release 0.4 readiness verdict with cut item 107, phase 10 queue, push batching 1 unpushed carried in, milestones rescored live external model call and human play remaining proof. Corpus zero errors zero warnings 118 references, style lint clean. Awaiting Dave asked once not re-asked: transcripts and Unweighed Ash graph promotion, clean_win fix, terminal effects approval, release 0.4 cut. Next item 101 multi quest session chain. Push batched, local commit only.
- Multi quest session chain done 2026-12-28 hourly run: item 101, tools/quest_chain.py chains two or more quest branch graphs through router_loop on one campaign state, clocks standing and discovered facts carry across quest boundaries with before and after snapshots asserted, chain position event id suffix prevents repeated quest collisions. Heat carry crosses threshold 3 into privilege bypass escalation, Bone Dust standing arms Unweighed Ash escalation, nine tests suite 195 passing coverage 73 of 73 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Terminal standing effects remain item 97 proposal awaiting Dave. Next item 102 terminal effects canvas. Push batched, local commit only.
- Terminal effects canvas done 2026-12-28 hourly run: item 102, tools/make_terminal_effects_canvas.py generates Vantarum Terminal Effects.canvas from item 97 proposal data, 21 terminals and 48 proposed effects as nodes with kind on the edge, 77 nodes 69 edges, proposal labeled draft bespoke only on group and headers, validation passed round trip ok orphans zero. Six tests suite 201 passing coverage 74 of 74 lint 100 parser 246 of 246, corpus 203 ready zero errors zero warnings 118 references. Terminal effects approval still awaits Dave, asked once, not re-asked. Next item 103 content expansion batch four. Push batched, local commit only.
- Content expansion batch four done 2026-12-28 hourly run: item 103, five draft objects from census gaps, skill.sieve_haul filling strength, ability.set_your_shoulder, table.furnace_belt_rumor, item.wage_guard_baton as third weapon, quest.the_cold_safe_receipt at The Cold Safe, bespoke only origin claude_draft, rubric 2.8 each accept and promotionReady, corpus 208 objects 203 ready 5 draft zero errors zero warnings 121 references, suite 201 passing after five stale count assertions updated, coverage 74 of 74 lint 100 parser 251 of 251, style lint clean. Awaiting Dave promotion, asked once. Next item 104 save slot quest state. Push batched, local commit only, fifth unpushed increment.
- Save slot quest state done 2026-12-28 hourly run: item 104, tools/quest_state.py, activeQuest position in campaign state and save slots, quest delta validated with branch clock in one event, resume at setback without rerolling the check, conditional reads current state, terminal saves and clears, old slot1 shape loads null, slot summary carries activeQuest. Thirteen tests suite 214 passing coverage 75 of 75 lint 100 parser 251 of 251, corpus 208 objects 203 ready 5 draft zero errors zero warnings 121 references. Batch four drafts and earlier decisions still await Dave, asked once, not re-asked. Next item 105 human play packet. Sixth unpushed increment, batched world-sim push this run.
- World-sim push open line 2026-12-28: items 99 to 104 batched push attempted twice, service restarted both times, verified head still 42abfe7729e1173b12790143120fe27b5052f421, push did not land. Local commit 3f5ba74 holds item 104. Carry as one open line, next run pushes snapshot before item 105.
- Human play packet done 2026-12-28 hourly run: item 105, tools/human_play_packet.py and human-play-packet-50.md draft bespoke only origin claude_draft, bribery ledger session Dave can run by hand, visible scene packet hidden count only with leak assertion, blank check record, Redmarket rumor oracle, GM only branch printout, event log, feedback questions. Seven tests suite 221 passing coverage 76 of 76 lint 100 parser 251 of 251, corpus 208 objects 203 ready 5 draft zero errors zero warnings 121 references. Awaiting Dave promotion and hand run, asked once. Next item 106 branch sweep armed clock starts. Batched world-sim push this run, seventh unpushed increment counting items 99 to 105.
- World-sim push 2026-12-28: main 595e0a0c64e9a226c0fc0eeb83c37dd6608b083b, 443 files, items 99 to 105 snapshot, batched push per Dave 2026-12-27, push open line closed. First attempt interrupted by service restart, verified head still 42abfe77 before retry.
- Branch sweep armed clock starts done 2026-12-28 hourly run: item 106, tools/branch_sweep.py clock starts mode and branch-clock-starts-51.md draft bespoke only origin claude_draft, heat and toxicity starts 0, 3, 6 nine cell grid per graph, seeds 0 to 999, 63 cells. Crisis reset share 0 everywhere, branch failure adds 1 so start 6 reaches 7, thresholds fired inside branch 0, crisis counter verified at start 9. furnace_negligence escalation 408 when toxicity at least 3, privilege_bypass 502 when heat at least 3, other five escalation 0 all starts, starts 3 and 6 identical terminals. Eight tests suite 229 passing coverage 76 of 76 lint 100 parser 251 of 251, corpus 208 objects 203 ready 5 draft zero errors zero warnings 121 references. Report awaits Dave promotion, asked once. Next item 107 release 0.4 cut on Dave approval. Push batched, local commit only, first unpushed increment since world-sim 595e0a0c.

- Promotions 2026-12-28 Dave approved: transcripts 42 and 45 ready, batch four five ready, corpus 208 ready.
- Cold Safe Receipt branch graph done 2026-12-28 hourly run: item 108, phase 11 queue items 108 to 115 appended in planning session, item 107 release 0.4 cut blocked on Dave approval asked once not re-asked. Eighth quest graph draft bespoke only origin claude_draft, read_the_drawer modifier 2 difficulty 12 clean_win reachable margin exactly 10 on roll 20, failure heat plus 1, White Tile standing conditional to escalation, seed 7 costly_win. Terminal effects proposal now eight graphs 24 terminals dry run 24 of 24, canvases regenerated 49 and 88 nodes zero orphans, export questBranches runtime 8 voyage 6 barred 2 zero leaks zero drift, suite 231 passing coverage 76 of 76 lint 100 parser 251 of 251, corpus 208 ready zero errors zero warnings 121 references. Awaiting Dave promotion, asked once. Next item 109 release 0.4 readiness refresh. Push batched, local commit only.
- Release 0.4 readiness refresh done 2026-12-28 hourly run: item 109, release-0-4-49.md refreshed post promotions, delta since 0.3 is 50 files 5051 insertions items 90 to 108, verdict ready to cut on Dave word, RELEASE.md still 0.3. Two stale item 108 test assertions fixed, clock sweep cells 72 and quest branch canvas 49 nodes 48 edges, suite 231 passing coverage 76 of 76 quality 100 parser 251 of 251, corpus 208 ready zero errors zero warnings 121 references, export questBranches runtime 8 voyage 6 barred 2 zero leaks zero drift. Next item 110 modifier sensitivity sweep. Push batched, local commit only, promotion push approval still pending.
