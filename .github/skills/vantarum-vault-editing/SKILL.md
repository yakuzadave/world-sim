---
name: vantarum-vault-editing
description: "Use when: creating, editing, expanding, validating, or refactoring Vantarum Hive Obsidian notes; YAML frontmatter; stable IDs; wiki links; hiddenInfo; Dataview dashboards; Templater templates; draft expansion content."
argument-hint: "Describe the Vantarum vault note/content change"
---

# Vantarum Vault Editing

Use this skill for safe edits to the Vantarum Hive Obsidian vault content.

## Produces

- Valid Obsidian Markdown game-object notes.
- YAML frontmatter that the Python sidecar can index and validate.
- Wiki links for human navigation and stable IDs for machine references.
- A validation/export report after content changes.

## When to Use

- Adding or editing notes under `00_System/`, `01_Rules/`, `02_World/`, `03_Factions/`, `04_Characters/`, `05_Player/`, or `06_Campaigns/`.
- Adding draft expansion content.
- Updating relationship fields such as `region` + `regionId` or `factions` + `factionIds`.
- Reviewing hidden information placement.

Do not use this skill for Python sidecar implementation; use `vantarum-sidecar-engineering` instead.

## Procedure

1. Read [`AGENTS.md`](../../../AGENTS.md) and relevant system docs instead of duplicating them:
   - [`00_System/Schema Notes.md`](../../../00_System/Schema%20Notes.md)
   - [`00_System/Agent Operating Notes.md`](../../../00_System/Agent%20Operating%20Notes.md)
   - [`00_System/Validation Checklist.md`](../../../00_System/Validation%20Checklist.md)
2. Inspect existing notes of the same type before creating a new pattern.
3. For every game object, include baseline frontmatter:
   - `id`
   - `type`
   - `name`
   - `status`
   - `known`
   - `export.voyage`
   - `export.bespoke`
   - `tags`
4. For relationship fields, include both forms when resolvable:
   - human field: `region: "[[Redmarket]]"`
   - machine field: `regionId: region.redmarket`
5. Put longer prose, procedures, examples, and GM material in the Markdown body.
6. Put hidden secrets in both `hiddenInfo` frontmatter and a GM-facing callout when appropriate.
7. Mark new expansion content as `status: draft` unless it is fully integrated and reviewed.
8. Do not place canonical game objects in `08_Templates/`, `09_Exports/`, or `99_Sidecar/`.
9. After content changes, run sidecar validation from the vault root.

## Validation Commands

Use PowerShell from the vault root:

```powershell
.\.venv\Scripts\vantarum validate --vault .
.\.venv\Scripts\vantarum validate --vault . --strict
.\.venv\Scripts\vantarum compile-runtime --vault . --output .\09_Exports\runtime_bundle.json
.\.venv\Scripts\vantarum compile-voyage --vault . --output .\09_Exports\voyage_export.json
.\.venv\Scripts\vantarum report --vault .
```

## Completion Checks

- Validation passes, or every warning/error is reported honestly.
- No unresolved links in `vantarum report` unless intentionally deferred.
- Player-facing notes do not reveal undiscovered `hiddenInfo`.
- Draft expansion content is clearly marked `status: draft`.
- Generated exports are refreshed if content affects runtime or Voyage output.
