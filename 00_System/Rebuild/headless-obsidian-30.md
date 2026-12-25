---
id: vantarum.synthesis.headless_obsidian_30
type: synthesis
name: Headless Obsidian and Templater Research
status: ready
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
  - vantarum/tooling
---

# Headless Obsidian and Templater Research

Researched 2026-12-25 at Dave direction.

## Findings

Obsidian CLI shipped in Obsidian 1.12, February 2026. It controls a running desktop app over IPC, 100 plus commands, file CRUD, properties, search, plugin commands, eval with full app object access. It is a remote control, not headless. First command launches app if closed. Enable in Settings, General, Command line interface.

Obsidian Headless is separate npm package obsidian-headless, Node 22 plus, command ob. Sync and Publish only, no plugin runtime, no Templater, no Dataview. Useful for vault sync to server, useless for template rendering.

True headless full app path exists through Electron flag ozone-platform headless, community verified May 2026. AppImage plus systemd service, CLI extracted, plugins enabled through eval setEnable, Templater invoked through eval create_new_note_from_template because core Templates command does not cover Templater. Works, fragile, version sensitive.

Templater through CLI when app runs: obsidian commands templater-obsidian lists commands, template hotkeys get command IDs, eval calls templater API directly to create note from template without opening it.

## Vantarum decision

Our templates use two expressions only, tp.file.title slug chain and tp.date.now. Full Obsidian runtime is overkill. Built tools/render_template.py headless subset renderer, unknown expressions raise instead of passing through. Verified Faction template renders faction.test_faction, Session renders session.20261225 with dates.

If templates grow prompts, user scripts, or Dataview logic, revisit Electron headless service. Until then Python renderer plus fmql plus python-frontmatter covers authoring without Obsidian open.

## Sources

Obsidian CLI page, Obsidian Headless help, obsidian-headless GitHub, community headless playbook May 2026, Templater CLI guide.
