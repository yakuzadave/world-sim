# Vantarum Sidecar

Python validation and export tools for the Vantarum Hive Obsidian vault.

The Obsidian vault is the canonical authoring layer. This sidecar is the compiler,
validator, migration surface, and agent-facing runtime adapter.

## Install

```bash
cd 99_Sidecar
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

On Windows PowerShell:

```powershell
cd 99_Sidecar
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
```

## Commands

```bash
vantarum seed --vault ..
vantarum index --vault ..
vantarum validate --vault ..
vantarum compile-runtime --vault .. --output ../09_Exports/runtime_bundle.json
vantarum compile-voyage --vault .. --output ../09_Exports/voyage_export.json
```

## Authoring Rules

- Markdown bodies hold readable lore, procedures, examples, secrets, and play notes.
- YAML frontmatter holds structured game object properties.
- Wiki links are for human navigation.
- Stable IDs are for Python, agents, and runtime references.
- Dataview is a dashboard layer, not the validator.
- Templater is a creation workflow, not the source of truth.
- Python is the judge. The judge wears a very small industrial helmet.