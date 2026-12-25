---
id: vantarum.synthesis.codebase_review_36
type: synthesis
name: Vantarum Codebase Review
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
  - vantarum/python
---

# Vantarum Codebase Review

Planning step 2026-12-25 at Dave direction.

## State

Corpus 193 objects, 136 ready, 57 draft, zero errors, zero warnings, zero gaps, zero boilerplate, zero one-way conflicts, 116 references resolved, 18 aliases. Tools 36 Python files, 2873 lines. Empty fields areas 12, hiddenInfo 7, imageUrl 6, damage 6, conditions 5.

Queue open items 33 export hardening, 34 canvas refresh, 35 world-sim reconciliation, 36 playtest two. Item 32 scene director already implemented, mark done.

## Gaps found

1. Tests cover validator, campaign state, dice only. New scripts promote, new_object, schema_lint, route_graph, scene_director, session_runner, export_compiler lack tests.
2. No shared corpus loader module. Audit, query, export, director, graph each reload frontmatter separately.
3. No requirements pinning beyond three packages, no README for tools, no command index.
4. Build corpus rerun hazard remains, manual edits overwritten, needs guard or retirement.
5. Export compiler no diff, no round trip, schema version fixed 1.
6. Canvas labels pre rename in several files.
7. World-sim original sidecar uninspected, duplication risk.
8. Draft count 57, promotion review two needed, attribute traits, routes, archetypes, quests, tables, NPCs.
9. Areas twelve locations empty, imageUrl and damage fields cleanup undecided.
10. Session runner single scene only, no multi scene transcript, no character sheet integration.

## Phase 3 tasks assigned

37. Shared corpus loader module, refactor export, director, graph, lint to use it, tests.
38. Test suite expansion, promote, new_object, schema_lint, route_graph, scene_director, session_runner.
39. Tools README and command index, requirements check.
40. Build corpus guard, dry run diff, manual edit protection, retirement decision packet.
41. Promotion review two, draft groups 57, recommend and hold.
42. Areas completion twelve locations, imageUrl damage cleanup.
43. Character sheet script, archetype point buy kit debts.
44. Oracle deck script, combined tables draw.
45. Balance report script, ability costs, skill coverage, item bands, trait counts.
46. Name lint script, ban list, duplicate names, alias collisions.
47. Rename object script, alias map, reference rewrite, audit gate.
48. Intake batch script, rename on ingest, ledger draft.
49. Multi scene session runner, transcript markdown, campaign state file persistence.
50. Trigger engine script, condition kinds, arming, cooldowns, allowlist compiler.
