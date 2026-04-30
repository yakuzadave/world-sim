---
name: vantarum-sidecar-engineering
description: "Use when: changing the Vantarum Python sidecar, Typer CLI, python-frontmatter IO, Pydantic models, vault indexing, validator, compiler, import_voyage, seed_vault, pytest tests, Ruff lint, runtime_bundle, or Voyage export logic."
argument-hint: "Describe the sidecar implementation task"
---

# Vantarum Sidecar Engineering

Use this skill for implementation work in `99_Sidecar/`.

## Produces

- Sidecar code changes that preserve the vault-as-source-of-truth model.
- Tests for importer, compiler, validator, indexer, and frontmatter behavior.
- Updated exports and reports after successful validation.

## When to Use

- Editing `99_Sidecar/vantarum_sidecar/*.py`.
- Adding CLI commands or flags.
- Modifying validation, indexing, import, compile, or seed behavior.
- Adding or updating pytest coverage under `99_Sidecar/tests/`.
- Debugging why validation, import, or export output changed.

## Procedure

1. Read current file contents before editing; files may have been changed by a formatter or another agent.
2. Reconfirm the existing behavior with focused commands when relevant:
   - `vantarum index --vault .`
   - `vantarum validate --vault .`
   - `vantarum compile-runtime --vault . --output .\09_Exports\runtime_bundle.json`
   - `vantarum compile-voyage --vault . --output .\09_Exports\voyage_export.json`
3. Preserve the core boundary:
   - Obsidian Markdown is canonical.
   - Python validates and compiles.
   - JSON is import/export, not source of truth.
4. Prefer small modules with explicit responsibilities:
   - `frontmatter_io.py` for Markdown/frontmatter IO.
   - `vault_index.py` for discovery and lookup.
   - `validator.py` for checks and reports.
   - `compiler.py` for runtime and Voyage output.
   - `import_voyage.py` for JSON-to-note conversion.
   - `cli.py` for command wiring only.
5. Add or update tests before claiming completion.
6. Keep generated caches out of the workspace; use `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`, and `ruff --no-cache` where useful.

## Required Checks

Run from the vault root after sidecar changes:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
.\.venv\Scripts\vantarum validate --vault .
.\.venv\Scripts\vantarum validate --vault . --strict
.\.venv\Scripts\vantarum compile-runtime --vault . --output .\09_Exports\runtime_bundle.json
.\.venv\Scripts\vantarum compile-voyage --vault . --output .\09_Exports\voyage_export.json
.\.venv\Scripts\python -m pytest -p no:cacheprovider .\99_Sidecar\tests
.\.venv\Scripts\ruff check --no-cache .\99_Sidecar
```

## Quality Criteria

- Existing seed workflow still works unless intentionally changed.
- Duplicate IDs fail validation.
- Duplicate names across different types warn but do not crash indexing.
- Templates and sidecar files are skipped from game-object indexing.
- Runtime bundle preserves IDs, metadata, Markdown body, relative path, export flags, and outbound links.
- Voyage export uses the expected section names and normalizes wiki links.
- Tests and Ruff pass, or failures are reported with exact output and next fixes.
