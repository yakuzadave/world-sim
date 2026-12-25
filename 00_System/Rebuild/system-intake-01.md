---
id: vantarum.intake.system_01
type: intake
name: Vantarum System Intake 01
status: draft
known: true
source_batch: system_folder_first_10
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/system
---

# Vantarum System Intake 01

First batch received in the Voyage worldbuilding side chat on 2026-12-25. Ten notes from the System folder. This file is an intake ledger, not canon. The uploaded notes remain the source material until Dave says otherwise.

## What this batch establishes

1. The vault is the source of truth. Voyage JSON is an export target, not the master copy.
2. Frontmatter carries structured fields. The Markdown body carries lore, hidden notes, examples, procedures, and GM guidance.
3. Stable IDs are for engine operations. Wiki links are for human navigation.
4. Hidden information stays hidden until campaign state marks it discovered.
5. The bespoke runtime bundle keeps stable IDs, Markdown bodies, and hidden GM material. The Voyage export strips Obsidian fields and normalizes wiki links to readable names.
6. Campaign state is event sourced. Agents propose events, Python validates them, and only validated events commit.
7. Expansion content stays draft until it survives validation, export, and at least one table facing review.
8. Faction consequences matter more than abstract difficulty.
9. Heat and toxicity are the current pressure loops to stabilize before radiation or power become full resources.

## Architecture as stated

```mermaid
flowchart LR
    Vault["Obsidian vault<br/>canonical authoring layer"]
    Sidecar["Python sidecar<br/>validate, compile, migrate"]
    Bundle["Bespoke runtime bundle<br/>IDs, metadata, bodies, links"]
    Voyage["Voyage JSON export<br/>stripped and normalized"]
    Agents["Agent roles<br/>propose events"]
    State["Campaign state<br/>validated events only"]
    Player["Player facing prose<br/>discovered material only"]

    Vault --> Sidecar
    Sidecar --> Bundle
    Sidecar --> Voyage
    Bundle --> Agents
    Agents --> Sidecar
    Sidecar --> State
    State --> Player
```

Agent roles named in the batch: Director, Mechanics, Faction, NPC, Validator, Renderer, Summarizer.

Runtime rule as written: agents can suggest, Python decides what becomes state.

## Inventory

- Export Notes, system.export_notes: Voyage as export target, bespoke bundle as agent runtime
- Agent Operating Notes, system.agent_operating_notes: frontmatter, body, hidden info, IDs, wiki links
- Location Settings, system.location_settings: region size, radii, travel, factions, generation, encounters
- Attribute Settings, system.attribute_settings: twelve attributes, point buy, low traits, resource links
- Import Voyage JSON, system.import_voyage_json: sidecar import modes, generated marker, validation flow
- Multi-Agent Runtime Design, system.multi_agent_runtime_design: event sourced state and seven agent roles
- Death Settings, system.death_settings: no permadeath, return with a changed cost
- Expansion Design Notes, system.expansion_design_notes: heat, toxicity, promotion review, guardrails
- Item Settings, system.item_settings: scrip, slots, categories, starting kit
- Combat Settings, system.combat_settings: combat XP, ability values, healing, damage types

All ten are marked status ready, known true, bespoke export true, and Voyage export false.

## Mechanics captured

### Attributes and resources

Attributes: movement, weapon_skill, ballistic_skill, strength, toughness, wounds, initiative, attacks, leadership, cool, willpower, intellect.

Starting value 3, starting points 8, max starting attribute 5, low attribute threshold 2, attribute bonus modifier 5.

Resource links, each at amount 1:

- toughness and wounds feed the wounds resource
- movement and strength feed stamina
- cool and leadership feed morale
- willpower and intellect feed focus

Low attributes carry narrative traits, for example slow or limping for movement, jumpy or easily rattled for cool, and suggestible or haunted for willpower.

Open point: the wounds attribute and the wounds resource share a name. The derivation formula for each resource is not stated in this batch.

### Combat

Minimum combat XP 1, base combat XP 90, ability cooldown 25, ability bonus 10, NPC daily healing 4.

Damage types: ballistic, blade, blunt, explosive, fire, thermal, shock, toxin, chemical, radiation, corrosion, pressure, sonic, psychic, void.

Open point: several types overlap in ordinary language, notably fire and thermal, toxin and chemical, and shock and sonic and pressure. The batch also says not every damage type is a promoted standalone mechanic yet, and radiation stays a damage label for now.

### Items

Currency is scrip. Slots: head, body, legs, feet, and hands for armor, mainhand and offhand for weapons, back for a tool, belt for four consumables, and implant for two augments.

Categories: Currency, Armor, Weapon, Tool, Consumable, Augment, Evidence, Trade Good.

Starting kit: patchwork_flak, stub_revolver, two filter_canister, medicae_patch, two ammo_handful, work_lamp.

Open point: Evidence and Trade Good have categories but no dedicated slot. That may be deliberate, since both read like carried story objects rather than worn gear.

### Locations

Region size 120, simple radius 2, complex radius 6, ten locations per region, average travel distance 12, minimum travel distance 2, five factions per region. New region generation and encounters are enabled.

Open point: units and the graph model behind size, radius, and travel distance are not stated in this batch.

### Death

Permadeath is false. Return routes include black clinic revival, guild debt surgery, illegal memory grafting, vat grown tissue, sump superstition, and a patron investment. The character keeps memories and most possessions, and something changes: debt, a missing implant, a scar, a rival claim, a lost favor, or a rumor that they came back wrong.

This is one of the strongest bespoke hooks in the batch. Death converts into faction and debt pressure instead of ending play.

## Expansion state captured

Current threads: heat, toxicity, Bone Dust Reclaimer routes in Sintered Barrens, Helix succession in Echo Helix Spire, and the furnace labor crisis.

Promoted on 2026-04-30: Heat Dump, Toxin Flush, Toxic Spill, Augment Glitch, Rumor Spread, Sintered Barrens, Bone Filter Fields, Shardwind Gate, Bone Dust Ties, Heat Magnet.

Held draft and bespoke only: Rumor Weave, Mind Bulwark, Echo Helix Spire, Helix Research Platform, Falling Spiral Hab, Helix Cultist, Radiation Scarred.

## Referenced but not in this batch

- Attribute notes, described as the canonical per attribute objects
- Starting item notes for the six starting item keys
- Location and faction notes behind the expansion threads
- Furnace Wage Guard, Grat Husk, Quota Failure, Quota Runner
- The sidecar itself, plus the 08_Templates, 99_Sidecar, and 09_Exports folders
- The Voyage or Vantarum JSON that the settings sections reconstruct

## Design questions worth settling early

1. Round trip fidelity versus clean redesign. Several values read like reconstructed Voyage numbers. Which ones must survive export unchanged, and which ones are ours to retune?
2. Hidden information granularity. Is discovery tracked per note, per field, or per fact? A single known flag will strain once an NPC is known but their secret is not.
3. Resource derivation. How exactly do paired attributes become wounds, stamina, morale, and focus, and what spends or restores each one?
4. Damage taxonomy. Which damage types are real mechanics, which are labels, and what separates the overlapping pairs?
5. Location graph. What do region size, radius, and travel distance measure, and how does a new region attach to a known one?
6. Event schema. What does a proposed event look like, and what can the validator reject? This is the core of the bespoke layer.
7. Death cost table. Is the return cost chosen by fiction, rolled, or priced by faction standing and debt?

## Working agreement proposed for this chat

- Dave sends batches by folder. Each batch gets an intake ledger like this one before any expansion writing.
- Canon, draft, and our new proposals stay labeled separately. Nothing in an intake file becomes canon by being summarized.
- Hidden material is treated as hidden in anything player facing.
- Vantarum stays separate from Kepler-7 unless Dave says to cross them.
