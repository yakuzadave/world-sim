---
id: vantarum.subagent_prompts
type: plan
name: Vantarum Subagent Prompt Library
status: ready
known: true
updated: 2026-12-25
tags:
  - vantarum/plan
  - vantarum/subagents
---

# Vantarum Subagent Prompt Library

Orchestrator prompts for fan out and bulk actions. Main agent serves as orchestrator, subagents execute bounded slices, Python delegates repetitive checks, cognition reserved planning, design judgment, promotion decisions, final audit, commit push.

Standing constraints every prompt inherits: read PLAN.md first, drafts draft bespoke only origin claude_draft never self promote, naming ban list, no em dash no double hyphens, hidden facts hidden, separate Kepler-7, audit after corpus changes, report numbers first, do not commit or push unless prompt says so, orchestrator commits.

## Prompt templates

### Corpus audit slice
Read PLAN.md and index.md. Audit assigned type or folder only. Run audit_corpus, schema_lint, report_generator. Return counts, errors, empty fields, draft list, exact file paths needing edits. Make no edits unless assigned. Numbers first.

### Content drafting slice
Read PLAN.md, adopted defaults, alias map. Draft assigned objects only, stated count, type, region or faction. Each object YAML front matter, stable ID, visual or demand fields per type, hidden fact where relevant, draft bespoke. Naming material institution trades debts. Return IDs created, audit result, promotion recommendation separate from draft status.

### Python tool slice
Read PLAN.md and tools/README.md. Implement assigned script only, shared corpus_loader where fitting, tests included, dry run where writes possible, JSON output. Run batch_runner. Return script path, tests passing, verified example output. No corpus edits.

### Rename and reference slice
Read alias map. Rename assigned objects only, formerName, alias IDs preserved, reference rewrite list, audit gate. Return old to new map, references changed, unresolved references. Orchestrator approves before apply when canon names change.

### Playtest simulation slice
Read PLAN.md, playtest slices, quest assigned. Simulate scene packet, check, validated event, rejected leak repair, clock threshold, rest recovery, criteria scored. Hidden text count only in player packet. Return event log, state changes, criteria pass fail, next pressure.

### Research slice
Research assigned topic only, primary sources first, return findings with source dates, applicability to Vantarum, recommended adoption or rejection, risks. No corpus edits, no canon change without orchestrator and Dave decision.

### Bulk edit slice
Apply assigned mechanical edit to assigned file list only, Python script preferred over manual edits, dry run diff first, audit after, return files changed count, diff summary, audit result. Stop on unexpected content, report plainly.

### Review slice
Review assigned files against PLAN.md standing rules, schema conventions, naming ban, hidden fact discipline, boilerplate, empty fields. Return findings ranked severity, exact paths, proposed fixes. Make no edits unless assigned.

## Orchestration rules

Fan out independent slices in parallel, one type, folder, script, or quest per subagent. Dependent work sequential. Orchestrator integrates, resolves conflicts, runs batch_runner, updates queue index space PLAN, commits pushes world-sim, reports Dave numbers first and next bundle.

Subagent results are evidence, not canon. Promotion, naming canon, schema decisions, Dave decisions stay orchestrator and Dave.
