---
id: system.import_voyage_json
type: config
name: Import Voyage JSON
status: ready
known: true
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/import
---

# Import Voyage JSON

Use the Python sidecar to split a Voyage or Vantarum JSON file into canonical Obsidian Markdown notes.

## Workflow

1. Put the source JSON somewhere outside `08_Templates/` and `99_Sidecar/`.
2. Run `vantarum import-voyage` with the desired mode.
3. Run validation.
4. Review `09_Exports/import_report.md`.
5. Compile runtime and Voyage exports only after validation is clean enough for the table.

## Import Modes

- `create-only` preserves existing notes and skips collisions.
- `overwrite` replaces generated notes from JSON.
- `merge` updates frontmatter while preserving hand-written bodies unless the body has the generated marker.

## Generated Marker

Imported generated bodies include:

`<!-- generated-by: vantarum_sidecar.import_voyage -->`

This tells merge mode that the body can be safely regenerated.