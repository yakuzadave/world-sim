---
id: vantarum.synthesis.world_sim_reconciliation_37
type: synthesis
name: World Sim Reconciliation
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
  - vantarum/world-sim
---

# World Sim Reconciliation

Inspected yakuzadave/world-sim main 2026-12-25.

Root folders 00_System, 01_Rules, 02_World, 03_Factions, 04_Characters, 05_Player, 06_Campaigns, 07_Indexes, 08_Templates, 09_Exports, 99_Sidecar, AGENTS.md, TaskNotes, .github.

Folder 07 is Indexes: Draft Content, Export Readiness, Faction, Hidden Info, Import Review, Location, Region, Relationship Audit, Rules indexes. Rebuild corpus has no indexes folder, generate from corpus later.

Original sidecar package vantarum_sidecar: cli, compiler, frontmatter_io, import_voyage, models, seed_vault, validator, vault_index. Tests twelve files compile exports, hooks, duplicate name, export report, frontmatter, import, runtime bundle, settings, slugify, validator, vault index.

Rebuild tools under 99_Sidecar/rebuild_tools complement original package, runtime validator, campaign state, scene director, session runner, dice, query, templater, export diff. No file name collision. Future merge path: rebuild runtime modules into vantarum_sidecar package, keep CLI entry points, reuse original compiler and import_voyage instead of duplicating export logic.
