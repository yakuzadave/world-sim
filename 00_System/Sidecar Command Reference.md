---
id: system.sidecar_command_reference
type: config
name: Sidecar Command Reference
status: ready
known: true
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/sidecar
---

# Sidecar Command Reference

Run commands from the vault root with the local Python environment active.

## Core Commands

- `vantarum seed --vault .`
- `vantarum index --vault .`
- `vantarum validate --vault .`
- `vantarum validate --vault . --strict`
- `vantarum validate --vault . --warnings-as-errors`
- `vantarum compile-runtime --vault . --output ./09_Exports/runtime_bundle.json`
- `vantarum compile-voyage --vault . --output ./09_Exports/voyage_export.json`
- `vantarum import-voyage --vault . --input ./source.json --mode create-only`
- `vantarum report --vault .`

## Reports

- Import reports are written to `09_Exports/import_report.md`.
- Export reports are written to `09_Exports/export_report.md`.