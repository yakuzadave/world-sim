# Vantarum Hive Agent Instructions

This workspace is an Obsidian vault for the Vantarum Hive RPG setting plus a Python sidecar in `99_Sidecar/`.

## Core model

- Treat the Obsidian vault as the canonical authoring layer.
- Treat JSON and Markdown reports in `09_Exports/` as generated outputs, not source material.
- Markdown bodies hold lore, procedures, examples, GM guidance, play advice, and secrets.
- YAML frontmatter holds stable IDs, typed properties, export flags, settings, and relationship IDs.
- Humans get wiki links such as `[[Redmarket]]`; machines get stable IDs such as `region.redmarket`.
- Use paired relationship fields whenever possible, for example `region: "[[Redmarket]]"` plus `regionId: region.redmarket`.
- Hidden material must stay out of player-facing notes unless campaign state says it has been discovered.

## Important directories

- `00_System/` — system docs, command references, design notes, validation/settings notes.
- `01_Rules/` — resources, attributes, skills, abilities, triggers.
- `02_World/` — realms, regions, locations.
- `03_Factions/`, `04_Characters/`, `05_Player/`, `06_Campaigns/` — authored game objects.
- `07_Indexes/` — Dataview dashboards; treat as views, not validation logic.
- `08_Templates/` — Templater templates; do not import generated game objects here.
- `09_Exports/` — generated exports and reports; regenerate with the sidecar.
- `99_Sidecar/` — Python validator/compiler/importer/runtime adapter and tests.
- `.github/` — Copilot instructions, prompts, skills, agents, and hooks.

## Must-read references for non-trivial work

- [`00_System/Schema Notes.md`](00_System/Schema%20Notes.md)
- [`00_System/Agent Operating Notes.md`](00_System/Agent%20Operating%20Notes.md)
- [`00_System/Validation Checklist.md`](00_System/Validation%20Checklist.md)
- [`00_System/Sidecar Command Reference.md`](00_System/Sidecar%20Command%20Reference.md)
- [`00_System/Expansion Design Notes.md`](00_System/Expansion%20Design%20Notes.md)
- [`00_System/Multi-Agent Runtime Design.md`](00_System/Multi-Agent%20Runtime%20Design.md)
- [`99_Sidecar/README.md`](99_Sidecar/README.md)

Reusable project prompts live in `.github/prompts/`, including:

- `.github/prompts/vantarum-vault-steward-expansion.prompt.md` — daily stewardship, controlled expansion, and runtime readiness.
- `.github/prompts/vantarum-import-hardening-expansion-promotion.prompt.md` — real JSON import hardening and migration verification.

## Sidecar commands

Run from the vault root with `.venv` available:

```powershell
.\.venv\Scripts\vantarum index --vault .
.\.venv\Scripts\vantarum validate --vault .
.\.venv\Scripts\vantarum validate --vault . --strict
.\.venv\Scripts\vantarum validate --vault . --warnings-as-errors
.\.venv\Scripts\vantarum compile-runtime --vault . --output .\09_Exports\runtime_bundle.json
.\.venv\Scripts\vantarum compile-voyage --vault . --output .\09_Exports\voyage_export.json
.\.venv\Scripts\vantarum report --vault .
```

For sidecar code changes, also run:

```powershell
.\.venv\Scripts\python -m pytest -p no:cacheprovider .\99_Sidecar\tests
.\.venv\Scripts\ruff check --no-cache .\99_Sidecar
```

## Editing rules for vault notes

- Read the target note before editing.
- Preserve hand-written Markdown bodies unless asked to rewrite them.
- Prefer structured frontmatter edits over broad text replacement; use helpers in `99_Sidecar/vantarum_sidecar/frontmatter_io.py` when automating.
- Every game object should include `id`, `type`, `name`, `status`, `known`, `export`, and `tags`.
- New or unreviewed expansion content should usually remain `status: draft` and `export.voyage: false`, while `export.bespoke: true` is fine for runtime-only content.
- Promote to `status: ready` and `export.voyage: true` only after validation, body review, relationship checks, tone review, and export verification.
- Keep secrets in `hiddenInfo` and GM-facing callouts; do not leak them into player-facing quickstarts or public summaries.

## Import and migration rules

- Never import unknown JSON directly into the canonical vault first.
- Create a scratch copy, run `vantarum import-voyage --mode merge`, validate the scratch vault, compile scratch exports, and review `09_Exports/import_report.md` plus `import_report.json`.
- Import-generated bodies contain `<!-- generated-by: vantarum_sidecar.import_voyage -->`; merge mode may rewrite those bodies but should preserve hand-written bodies.
- Promote only reviewed, clean objects into the canonical vault.

## Validation expectations

- Duplicate stable IDs are errors.
- Duplicate `(type, name)` pairs are errors.
- Duplicate display names across different types are warnings unless explicitly allowlisted in `00_System/Validation Settings.md`; `resource.wounds` and `attribute.wounds` intentionally share `name: wounds`.
- Templates, sidecar files, generated exports, and `.github/` customizations should be skipped from game-object indexing.
- Before reporting completion after content changes, run validation and compile affected exports.
- Before reporting completion after sidecar changes, run pytest, Ruff, validation, strict validation, warnings-as-errors validation, runtime compilation, and Voyage compilation.

## Runtime-readiness rules

- The runtime bundle is read-only input for a future bespoke multi-agent engine.
- Runtime-facing objects should preserve stable ID, type, metadata, Markdown body, relative path, outbound links, export flags, status, known state, hiddenInfo, and relationship IDs.
- Future campaign-state changes should be written as validated event/session/campaign notes, not by mutating generated JSON.
- Preferred runtime pattern: LLM agents propose events, Python validates events, and only validated events are committed.

## Sidecar architecture

Key modules:

- `cli.py` — Typer commands.
- `vault_index.py` — Markdown discovery, ID/type/name indexes, wikilink extraction.
- `validator.py` — schema, reference, duplicate, and consistency checks.
- `compiler.py` — runtime bundle and Voyage-shaped JSON exports.
- `import_voyage.py` — Voyage/Vantarum JSON importer and import reports.
- `frontmatter_io.py` — Markdown/frontmatter loading and saving.
- `seed_vault.py` — seed content generator.
- `models.py` — Pydantic models for note types.

Use [`00_System/Validation Checklist.md`](00_System/Validation%20Checklist.md) and [`09_Exports/export_report.md`](09_Exports/export_report.md) to confirm export health.