---
id: vantarum.synthesis.python_utility_plan_35
type: synthesis
name: Vantarum Python Utility Plan
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
  - vantarum/python
---

# Vantarum Python Utility Plan

Current scripts: audit_corpus, corpus_query, vantarum_dice, templater_py, render_template, export_compiler, push_world_sim, character_check, canvas_report, build_corpus, apply_renames, wire_world, draft_gap_fill, make_templates.

## Tier 1, runtime core

1. runtime_validator.py. Event schema, typed deltas, hidden leak check, clock thresholds, one repair attempt, reason codes. Tests required.
2. campaign_state.py. Load, save, apply validated event, discovered and suspected facts, faction standing, debts, armed triggers, cooldowns, last event ID.
3. scene_director.py. Scene packet in, faction move, NPC demand prompt, trigger check, event proposals out. Deterministic seed mode.
4. trigger_engine.py. Condition kinds, arming, cooldownScenes, script allowlist compiler, threshold triggers.

## Tier 2, authoring speed

5. new_object.py. Templater Python front end, create object from template, ID slug, audit after create.
6. rename_object.py. Rename with alias map update, reference rewrite, formerName, audit gate.
7. promote.py. Promote draft group by ID list, provenance, export flags, export recount, decision log.
8. intake_batch.py. Authored batch ingest, rename on ingest, fmql friendly check, intake ledger draft.
9. canvas_refresh.py. Regenerate region, location, faction, route canvases from corpus, PyJSONCanvas orphan check.

## Tier 3, quality gates

10. schema_lint.py. Per type required fields, parallel arrays, link and ID agreement, empty field census with thresholds.
11. route_graph.py. Reachability, toll totals, pressure per route, isolated locations.
12. balance_report.py. Ability costs, skill coverage, item cost bands, trait category counts, faction escalation coverage.
13. export_diff.py. Runtime and Voyage export diff against previous, draft leak alarm, stable ordering check.
14. name_lint.py. Ban list, material institution test prompts, duplicate display names, alias collisions.

## Tier 4, play support

15. session_runner.py. Scene packet, check, event, rest, summary loop with seed, transcript markdown out.
16. character_sheet.py. Archetype plus point buy to character note, resources, traits, kit, debts.
17. oracle_deck.py. Tables combined, weighted rumor encounter toll draw, faction and trigger links surfaced.

Build order recommendation: runtime_validator, campaign_state, promote, new_object, schema_lint, route_graph, scene_director, session_runner. Each script ships with tests, audit gate, world-sim push.
