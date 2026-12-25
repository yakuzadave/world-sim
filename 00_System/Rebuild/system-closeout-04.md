---
id: vantarum.intake.system_closeout_04
type: intake
name: Vantarum System Closeout
status: draft
known: true
source_batch: validation_settings_and_checklist
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/system
  - vantarum/validation
---

# Vantarum System Closeout

Validation Settings and Validation Checklist received on 2026-12-25, closing the System section at twenty two notes plus four workflow canvases. This file is an intake ledger, not canon.

## Validation policy captured

- Duplicate display name policy: warn
- Duplicate stable ID policy: error
- Duplicate type and name pair policy: error
- Unresolved link policy: error

One deliberate exception is recorded with its reason. Wounds may appear as both attribute.wounds and resource.wounds because wounds is intentionally both a Warhammer style attribute and a health resource. All other duplicate display names surface during validation.

That closes the naming question from batch one. The shared name is a design choice with a validator exception, not an accident. What remains open is the derivation formula between the attribute and the resource.

## Validation checklist captured

Before a session or export:

1. Run the Python validator.
2. Confirm all IDs are stable and unique.
3. Confirm every relationship ID points to an existing note.
4. Confirm player facing notes do not reveal hidden information.
5. Confirm Dataview dashboards show expected draft and ready objects.
6. Compile the runtime bundle after validation passes.

New detail: Dataview dashboards exist and track draft and ready objects. They have not been received yet.

## System section, complete picture

The section defines a vault first worldbuilding system with a bespoke runtime:

- Authoring: one Markdown file per object, frontmatter for structure, body for lore and GM guidance, hiddenInfo for secrets, stable IDs for machines, wiki links for humans.
- Export: Voyage JSON is a stripped export target. The bespoke bundle preserves IDs, bodies, and hidden GM material.
- Import: scratch vault first, merge mode, test first repair on schema drift, selective promotion.
- Runtime: context packet with visible and GM hidden facts, agent sequence from Director to Summarizer, Python validation before commit, Renderer after commit.
- World: Vantarum Hive on Kharon VI, street level stakes, faction consequences, quest recipe with five ingredients, eleven story starts on one construction.
- Mechanics: twelve attributes, four player resources, heat and toxicity pressure clocks, skills, items and slots, combat values, death returning with a changed cost.
- Guardrails: draft until validation, export, and table review. Heat and toxicity proven before radiation or power. Secrets stay local. Generated exports are never edited as source.

## Open questions leaving the System section

1. Hidden information granularity and hiddenInfo shape, plus how discovery flips a fact to visible.
2. Damage scale seam between Voyage NPC health and bespoke resource tracks.
3. Resource derivation formulas, including attribute.wounds into resource.wounds.
4. Heat and toxicity as spendable tracks, referee clocks, or both, and what fires at full.
5. Event schema shape and validator rejection rules in code.
6. Damage type taxonomy, location graph units, and round trip fidelity for reconstructed numbers.
7. Folders 04, 07, and 08, Dataview dashboards, AGENTS.md, the vault steward prompt, and sidecar internals.

Next section can now land on a settled foundation. Rules, World, Factions, Player, and Campaigns material will answer several of these by example.
