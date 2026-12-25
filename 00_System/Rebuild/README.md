---
id: vantarum.readme
type: synthesis
name: Vantarum
status: ready
known: true
tags:
  - vantarum/readme
---

# Vantarum

Street level survival inside a vertical hive where clean air, heat, law, debt, space, and memory are sold as privileges.

Obsidian vault corpus is source of truth. Voyage JSON is export target. Bespoke runtime preserves stable IDs, hidden facts, typed metadata, Markdown bodies, campaign state.

## Layout

- corpus: 133 objects, rules, world, factions, NPCs, player items and traits, templates
- tools: Python audit, dice, oracle, corpus query, Templater equivalent, canvas tools
- build-queue.md: hourly incremental building queue
- index.md: intake index and settled decisions

## Tooling

Python 3.11 plus. Install fmql, python-frontmatter, PyJSONCanvas. Run tools/audit_corpus.py after corpus changes. Render templates with tools/templater_py.py, no Obsidian required.
