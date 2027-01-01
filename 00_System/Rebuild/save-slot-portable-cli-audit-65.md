---
export:
  bespoke: true
  voyage: true
id: vantarum.synthesis.save_slot_portable_cli_audit
known: true
name: Save Slot Portable CLI Audit
origin: claude_draft
promoted: '2026-12-31'
received: 2026-12-31
status: ready
tags:
- vantarum/synthesis
type: synthesis
---

# Save Slot Portable CLI Audit

Queue item 148, 2026-12-31. Draft, bespoke only, origin claude_draft, awaiting Dave promotion.

Scope: the command line over `tools/save_slot_portable.py`, which item 142 shipped with flags only. Export and import already worked through those flags. The audit probed the failure paths in a temporary root and found four gaps, each now fixed and covered by tests in `tools/test_save_slot_portable.py`.

## Findings and fixes

1. Export silently overwrote an existing bundle file. Import already refused to overwrite a slot, export had no matching guard, so a bundle on disk could be replaced without a word. `write_export` now raises `FileExistsError` on an existing target unless overwrite is set, and the file is left byte identical on refusal.
2. Filesystem failures raised tracebacks. Exporting onto a directory or importing from a directory escaped as `IsADirectoryError`, because the handler caught only value errors and two named file errors. The handler now catches `OSError` whole, so missing slots, missing bundle files, directories, and permission failures all surface as one JSON error line with exit 1.
3. Conflicting or orphaned flags were silently ignored. Export and import together ran only the export, a slot flag alone fell through to a full audit, and name or overwrite alone did nothing. Each of those is now a usage error with exit 2 and one JSON error line, and nothing runs.
4. Validation errors echoed input values. A bundle with a bad state field surfaced the raw model error, which includes the offending value. That is the wrong surface for private save data. Errors now name the failing field path and message only, malformed JSON reports line and column only, and suspected fact IDs never reach stdout. The bundle file itself still carries them, as the slot file does, and stays private save data.

## Command surface

Subcommands are the primary form. `audit` takes an optional root and report path. `export` takes a slot name and a bundle path, with root and overwrite options. `import` takes a bundle path, with root, name, and overwrite options. The item 142 flags keep working with no subcommand, so existing invocations and the round trip audit report path are unchanged. Success output stays counts and names only: exported slot, path, kind, and schema version, or the imported slot name. Exit codes are 0 on success, 1 on validation or filesystem failure or audit errors, and 2 on usage mistakes.

## Evidence

Six tests added, fourteen in the file. They cover the subcommand round trip with suspected facts absent from stdout and present in the private bundle, export overwrite refusal then allowance, import overwrite refusal then rename then overwrite, bad kind, bad schema version, bad state, and malformed JSON with no values echoed and no slot written, eight usage conflict shapes, and four filesystem failure shapes. Full suite, corpus audit, schema lint, quality, parser, and export numbers are recorded in the queue and index entries for item 148.

## Open

Nothing in this item needs a Dave decision. The report itself is a draft awaiting promotion, and the bundle format is unchanged at kind `vantarum.save_slot`, schema version 1, so bundles written before this item import exactly as before.
