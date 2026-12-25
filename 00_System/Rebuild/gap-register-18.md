---
id: vantarum.synthesis.gap_register_18
type: synthesis
name: Vantarum Gap Register
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
---

# Vantarum Gap Register

Gaps ranked by load, audited 2026-12-25 against corpus of 80 objects, zero errors, 38 references resolved, 11 gap targets.

## Tier 1, load bearing, fill next

Factions, eleven referenced, none received. Spire Regents and Chrome Sepulcher carry six references each. Bone Dust Reclaimers, Free Coil Union, Gravewater Kin, Helix Furnace Combine, Ledger Guild, and Null Cartel carry five each. Municipal Enclosure, Helix Ascendants, and Velvet Circuit carry three each. Triggers surface factions, routes are owned by factions, regions and locations list factions, quest recipe needs conflicting faction interests. Nothing else can be tested honestly until faction notes exist with wants, leverage, escalation moves, and what they sell.

Items, none received. Starting kit named in Item Settings: patchwork flak, stub revolver, filter canisters, medicae patch, ammo, work lamp. Slots, categories, scrip currency all defined, no item objects. Skills startingItems empty everywhere points here. Route tolls and clinic debt need item and currency objects to land on.

Traits, none received. Heat Magnet, Bone Dust Ties, and Radiation Scarred named in expansion material. Low attribute traits live in Attribute Settings, high traits do not exist. Player folder 05_Player seen in canvases with Traits inside.

Campaign state and event templates, none received. Adopted event schema and fact level hiddenInfo have no authored template to test against. Session notes, discovered fact storage, clock state, debt state all unspecified in received material.

## Tier 2, referenced and waiting

NPCs and characters. Story starts name an Enclosure officer, Brakk Helix-Low, Vexa Morrowglass, Mire-Anka, Auditor Sella Vane. No NPC schema received. Faction agents in runtime design need NPC objects to speak through.

Quests and jobs. Quest recipe adopted as validator gate, no quest objects received. Story starts exist as System prose, not as quest notes with client, location, factions, noncombat route, consequence fields.

Sidecar code, tests, seed and index behavior. Commands named, implementation unseen. Adopted validator additions and script allowlist cannot be checked against real code yet.

AGENTS.md and vault steward prompt. Authoring workflow starts there, neither received.

Dataview dashboards. Named in Validation Checklist, none received.

Folders 04 and 07 unnamed in received material. NPCs, characters, quests, or jobs are plausible, unconfirmed.

## Tier 3, schema and content debt inside received material

Empty fields trio: skill startingItems empty on nine, region imageUrl empty on six, location areas empty on twelve. One cleanup pass decides grant, populate, or retire for each.

Boilerplate: skill Use When identical on nine, region Public Texture identical on core four, location Scene Pressures identical on core six. Expansion notes carry specific text and are the template.

HiddenInfo strings on six regions and twelve locations await fact level conversion with IDs, audience, reveal conditions, chain links. Six chains already mapped in world-wiring-17.md.

Name and relationship conventions flip per type. Attributes and resources machine key in name, skills abilities triggers regions locations human name. Wiki link plus ID against machine key plus ID against parallel arrays. Convention table needed before validator hardens.

Radius scale: locations 8 to 12 against Location Settings complex radius 6. Rescale or retire settings values.

Draft objects awaiting promotion review: Read the Paint, Rumor Weave, Mind Bulwark, Quota Failure, Echo Helix Spire, Helix Research Platform, Falling Spiral Hab. Seven drafts, all authored, all bespoke only.

## Tier 4, proposals awaiting Dave decision

Ability normalization: prerequisites, costs, conditions split; cooldown as scenes; bonus by effect kind.
Attribute point buy costs and high traits at value 5.
Skill check model, XP by consequence, learning as downtime, Lie Low heat relief.
Trigger script allowlist compilation, condition kinds, recurring cooldowns.
Schema convention table per type.
Fact chain conversion.

## Recommended fill order

1. Factions, authored batch if it exists, else Muse drafts from reference load for Dave to promote or replace.
2. Items starting kit plus toll and debt objects, small schema, closes three references at once.
3. Traits including low and high attribute traits.
4. Campaign state and event templates, then playtest slice at Countinghouse.
5. NPCs and quests once factions give them somewhere to stand.
6. Sidecar material whenever Dave wants code checked against design.
