---
description: "Use when inspecting or changing Vantarum generated export artifacts, runtime_bundle.json, voyage_export.json, export_report.md, import_report.md, or files under 09_Exports."
name: "Vantarum Generated Exports"
applyTo:
  - "09_Exports/**"
---

# Vantarum Generated Export Rules

- Do not hand-edit generated exports as the primary fix. Update source vault notes or sidecar compiler/importer logic, then regenerate exports.
- Runtime bundles should preserve stable IDs, types, metadata, Markdown bodies, relative paths, export flags, and outbound links.
- Voyage exports should strip Obsidian-only/runtime-only fields and normalize wiki links to plain names where the Voyage shape expects names.
- Use `09_Exports/export_report.md` as a health snapshot, not as canonical data.
- If an export looks wrong, trace it back to the source note and the relevant compiler/importer function before editing output.
- After regeneration, validate the vault and note any expected warnings, especially the intentional duplicate display name `wounds` across `resource` and `attribute`.
