---
description: "Use when creating or editing canonical Vantarum Hive Obsidian vault notes, YAML frontmatter, stable IDs, wiki links, hiddenInfo, Dataview Bases, Templater templates, rules, world, faction, character, player, or campaign content."
name: "Vantarum Vault Notes"
applyTo:
  - "00_System/**/*.md"
  - "01_Rules/**/*.md"
  - "02_World/**/*.md"
  - "03_Factions/**/*.md"
  - "04_Characters/**/*.md"
  - "05_Player/**/*.md"
  - "06_Campaigns/**/*.md"
  - "07_Indexes/**/*.base"
  - "08_Templates/**/*.md"
---

# Vantarum Vault Note Rules

- Treat the Obsidian vault as the canonical authoring layer. JSON in `09_Exports/` is generated output.
- Read the target note before editing and preserve hand-written Markdown unless explicitly asked to rewrite it.
- For game-object notes, keep required frontmatter: `id`, `type`, `name`, `status`, `known`, `export`, and `tags`.
- Use wiki links for humans and stable IDs for machines. When editing relationships, prefer paired fields such as `region: "[[Redmarket]]"` and `regionId: region.redmarket`.
- Keep secrets out of player-facing notes unless campaign state marks them discovered. Store hidden material in `hiddenInfo` and GM-facing body sections/callouts.
- New expansion content should remain `status: draft` until validated, exported, and reviewed.
- Do not put canonical game objects in `08_Templates/`; templates are creation aids only.
- Treat `07_Indexes/` Dataview/Bases files as views, not validation logic.
- After meaningful content changes, run vault validation and regenerate affected exports before reporting completion.
