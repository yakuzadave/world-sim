---
description: "Use when editing the Vantarum Python sidecar: Typer CLI, python-frontmatter IO, Pydantic models, vault_index, validator, compiler, import_voyage, seed_vault, pytest tests, Ruff lint, runtime bundle, or Voyage export behavior."
name: "Vantarum Sidecar Python"
applyTo:
  - "99_Sidecar/**/*.py"
  - "99_Sidecar/**/*.toml"
  - "99_Sidecar/**/*.md"
---

# Vantarum Sidecar Python Rules

- Preserve the architecture boundary: Markdown vault notes are canonical; the sidecar indexes, validates, imports, compiles, and reports.
- Keep responsibilities separated: `frontmatter_io.py` handles Markdown/frontmatter IO, `vault_index.py` discovers objects, `validator.py` checks rules, `compiler.py` writes exports, `import_voyage.py` imports JSON, and `cli.py` wires commands.
- Use stable IDs for machine references; do not depend on display names when a stable ID is available.
- Preserve hand-written note bodies. Import merge behavior may rewrite generated bodies only when the `generated-by` marker allows it.
- Exclude non-game-object customization/support folders from indexing, including `.obsidian`, `.github`, `.agents`, `.copilot`, `.claude`, `.vscode`, `08_Templates`, and `99_Sidecar`.
- Add or update focused pytest coverage for importer, validator, compiler, indexer, and frontmatter behavior when changing those areas.
- Use cache-minimizing checks: `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`, and `ruff check --no-cache`.
- Before completion after sidecar changes, run validation, strict validation, export compilation, tests, and Ruff.
