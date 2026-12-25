---
id: vantarum.intake.canvas_03
type: intake
name: Vantarum Canvas Intake 03
status: draft
known: true
source_batch: workflow_canvases_4
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/workflow
---

# Vantarum Canvas Intake 03

Four Obsidian canvas files received in the Voyage worldbuilding side chat on 2026-12-25: Authoring Workflow, Import Migration Workflow, Runtime Simulation Workflow, and Heat Toxicity Expansion Workflow. Parsed as JSON, nodes and edges read directly. This file is an intake ledger, not canon.

## The four workflows

### Authoring, the daily loop

Start with AGENTS.md, then the vault steward expansion prompt, then Schema Notes. Choose one of five work modes: content expansion, content refinement, import and migration, sidecar development, or runtime preparation.

Edit source notes by reading target files first, preserving stable IDs, pairing wiki links with stable IDs, and keeping new mechanics draft and bespoke only unless reviewed. Then the Validation Checklist, then index, validate, strict validation, warnings as errors when relevant, compile runtime and Voyage exports, and read the export report.

Hard rule: never edit generated exports as source. If an export looks wrong, fix the Markdown source or the sidecar compiler and regenerate. The sidecar owns outputs.

### Import migration, scratch first

Never import unknown JSON directly into the canonical vault. Identify the real source file and record path, schema variants, unsupported sections, and unresolved relationships. Copy the canonical vault outside the workspace as a scratch vault, import into scratch with merge mode, and keep scratch until reviewed.

Validate scratch with index, validate, strict validation, compile runtime, compile Voyage, and report. The realistic legacy import test covers this path. If real schema drift appears, add tests first, patch importer, compiler, or validator, then rerun the scratch import.

Promotion is deliberate and selective. Do not bulk copy everything. Promote only clean notes that preserve source of truth and pass validation. Validation Settings carries the policies, and the export report carries export health.

This answers a batch one question in part: import is a migration discipline with a scratch boundary and a test first repair loop, not a one shot conversion.

### Runtime simulation, the turn loop

Compile the runtime bundle from the vault. Assemble a context packet: current scene, relevant objects, relationship IDs, visible facts, hidden facts allowed for GM agents, and campaign state.

Then the agent sequence runs in order:

1. Director frames scene, stakes, clocks, and immediate pressures without mutating source files.
2. Mechanics proposes checks, resource changes, trigger activation, cooldowns, and consequence severity.
3. Faction and NPC agents use relationship IDs to propose reactions, offers, threats, witnesses, and debt consequences.
4. Validator: Python validates proposed events before anything commits. Invalid or unsupported events are rejected, checked against the Validation Checklist.
5. Accepted changes become event, session, and campaign notes, not direct mutations to generated JSON.
6. Campaign State updates.
7. Renderer writes player facing narration. Summarizer updates session memory and campaign notes after validation.

Runtime invariant, stated on the canvas: LLM agents propose events, Python validates events, only validated events are committed.

Two details matter here. The context packet splits visible facts from hidden facts allowed for GM agents, which means hidden information is already treated as fact level material with an audience, even if the schema shape is still open. And the Renderer runs after commit, so player facing prose describes validated state rather than inventing state and hoping validation catches up.

### Heat and toxicity, the controlled expansion batch

Heat and toxicity are pressure clocks. Heat tracks attention, warrants, witnesses, and faction scrutiny. Toxicity tracks bad air, chemical exposure, poisons, and leaking implants.

The loop is fully wired on the canvas:

- Heat is managed by the Heat Sink skill, which unlocks the Heat Dump ability. Heat triggers Heat Spike, and Rumor Spread carries its public consequences. Heat Magnet is the player trait burden.
- Toxicity is resisted by Chem Resilience and detected by Hazard Scan. Chem Resilience unlocks Toxin Flush. Toxicity triggers Toxic Spill, and Augment Glitch is the implant leak route.
- The Bone Dust Reclaimers work the Sintered Barrens, with Bone Filter Fields as a location and Shardwind Gate as the gateway. Bone Dust Ties is the affiliation trait.

Guardrail restated: prove heat and toxicity first. Do not promote radiation or power as core mechanics until this loop has play evidence.

Note the naming split. The four player resources are wounds, stamina, morale, and focus. Heat and toxicity live in the same Resources folder but behave as pressure clocks with triggers and public consequences. Whether they are tracks the player spends, clocks the referee advances, or both is the key mechanic question in this batch.

## Vault structure revealed

File nodes across the four canvases expose the vault layout. Inferred from paths, not yet confirmed by a folder listing:

- 00_System: schema, settings, guides, validation
- 01_Rules: Resources, Skills, Abilities, Triggers
- 02_World: Regions, Locations
- 03_Factions
- 05_Player: Traits
- 06_Campaigns: Active Campaign, with Campaign State
- 09_Exports: runtime bundle, Voyage export, import and export reports
- 99_Sidecar: Python package, tests, README
- Root: AGENTS.md and a vault steward expansion prompt under .github/prompts

Folders 04, 07, and 08 are not named in any canvas so far. NPCs, items, and templates are plausible occupants based on earlier batches, but that is a guess until a batch confirms it.

## Combined picture

```mermaid
flowchart TD
    Author["Authoring loop<br/>edit notes, validate, compile"]
    Import["Import migration<br/>scratch vault, test first, promote selectively"]
    Bundle["Runtime bundle"]
    Context["Context packet<br/>visible facts, GM hidden facts, state"]
    Agents["Director, Mechanics, Faction and NPC<br/>propose events"]
    Validator["Python validator"]
    Events["Event and campaign notes"]
    Render["Renderer and Summarizer"]
    Expansion["Heat and toxicity batch<br/>pressure clocks with triggers"]

    Import --> Author
    Author --> Bundle
    Bundle --> Context
    Context --> Agents
    Agents --> Validator
    Validator --> Events
    Events --> Render
    Expansion --> Author
    Expansion --> Agents
```

## Referenced but not yet received, in priority order

1. Validation Settings and Validation Checklist. They carry the policies every workflow leans on.
2. AGENTS.md and the vault steward expansion prompt. They define how an agent is expected to work in the vault.
3. Sidecar README, importer code, and the realistic legacy import test. They show what validation and compilation actually do today.
4. Resource notes for heat, toxicity, wounds, stamina, morale, and focus.
5. Campaign State and any event or session note template.
6. Skills, abilities, triggers, and traits named on the heat and toxicity canvas.
7. Bone Dust Reclaimers, Sintered Barrens, Bone Filter Fields, Shardwind Gate.

## Questions updated

Answered or narrowed by this batch:

- Pressure clocks exist as a named mechanic, with heat and toxicity as the worked examples.
- Hidden facts are handled at fact level in the context packet, with a GM audience split.
- Renderer runs after validation and commit.
- Import has a scratch boundary, a test first repair loop, and selective promotion.

Still open:

1. Heat and toxicity: spendable tracks, referee clocks, or both? What advances them, what relieves them, and what fires at full?
2. Event schema shape and validator rejection rules in code, not just in principle.
3. Hidden fact shape in frontmatter and how discovery flips a fact from GM only to visible.
4. Damage scale seam from batch two, untouched by this batch.
5. Folders 04, 07, and 08, and where NPCs, items, and templates live.
