---
export:
  bespoke: true
  voyage: false
id: system.export_notes
known: true
name: Export Notes
status: ready
tags:
- vantarum/config
- vantarum/system
- vantarum/export
type: config
---

# Export Notes

Voyage JSON is an export target, not the source of truth.

The bespoke runtime bundle preserves stable IDs, Markdown bodies, and hidden GM material for agent-facing runtime support.

The Voyage-shaped export strips Obsidian-only fields and normalizes wiki links to readable names.
