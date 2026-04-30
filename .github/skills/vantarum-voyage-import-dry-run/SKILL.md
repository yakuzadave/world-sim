---
name: vantarum-voyage-import-dry-run
description: "Use when: importing, migrating, testing, or dry-running Vantarum/Voyage JSON into the Obsidian vault; scratch vault import; import-voyage create-only, merge, overwrite; import_report; validating imported notes."
argument-hint: "Path to source JSON and desired import mode"
---

# Vantarum Voyage Import Dry Run

Use this skill to test a Voyage/Vantarum JSON import safely before touching canonical notes.

## Produces

- A temporary scratch vault import.
- Import, validation, and compile results.
- A recommendation for whether to import into the canonical vault.

## When to Use

- Testing a real legacy Voyage JSON file.
- Debugging importer mappings.
- Comparing `create-only`, `merge`, and `overwrite` behavior.
- Verifying relationship inference before committing notes.

## Import Modes

- `create-only`: preserve existing notes and skip collisions.
- `merge`: update frontmatter and preserve hand-written bodies unless the generated marker is present.
- `overwrite`: replace imported note frontmatter and generated body.

Import guidance lives in [`00_System/Import Voyage JSON.md`](../../../00_System/Import%20Voyage%20JSON.md).

## Procedure

1. Confirm the source JSON path and import mode.
2. Create a temporary scratch vault outside the canonical vault.
3. Run `vantarum import-voyage` against the scratch vault.
4. Run validation against the scratch vault.
5. Compile the scratch Voyage export.
6. Review `09_Exports/import_report.md` and warnings.
7. Delete the scratch vault when finished.
8. Only then recommend canonical import mode.

## PowerShell Template

Run from the canonical vault root and replace `$sourceJson` as needed:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$sourceJson = '.\source.json'
$scratch = Join-Path $env:TEMP ("vantarum_scratch_vault_" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $scratch | Out-Null
.\.venv\Scripts\vantarum import-voyage --vault $scratch --input $sourceJson --mode merge
.\.venv\Scripts\vantarum validate --vault $scratch
.\.venv\Scripts\vantarum compile-voyage --vault $scratch --output (Join-Path $scratch "09_Exports\voyage_export.json")
Write-Output "scratch_vault=$scratch"
```

Remove the scratch vault after reviewing results:

```powershell
Remove-Item -Recurse -Force $scratch
```

## Completion Checks

- Import report lists created, updated, skipped, and warnings.
- Validation passes, or every failure is explained with the exact problematic note/field.
- Relationship fields include both wiki links and stable IDs where resolvable.
- Scratch export compiles.
- Canonical vault remains untouched unless explicitly requested after the dry run.
