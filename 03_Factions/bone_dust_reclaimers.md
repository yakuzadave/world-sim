---
baseLocation: '[[Ash Sieve Yard]]'
baseLocationId: location.ash_sieve_yard
conflictIds:
- faction.helix_furnace_combine
conflicts:
- '[[Helix Furnace Combine]]'
escalation: Heat 3 salvage share doubled, heat 6 ash road closed, heat 10 bone tags
  confiscated.
export:
  bespoke: true
  voyage: true
factionType: minor
hiddenFacts:
- audience: gm
  id: fact.bone_dust_reclaimers.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Their best salvage is documentary evidence, not metal.
  truth: Their best salvage is documentary evidence, not metal.
hiddenInfo: Their best salvage is documentary evidence, not metal.
id: faction.bone_dust_reclaimers
known: false
leader: '[[Toma Bone-Dust]]'
leaderId: npc.toma_bone_dust
name: Bone Dust Reclaimers
promoted: '2026-12-25'
sells: Salvage, evidence, remains, silence.
signature: Gray tarps, bone sieves, ash masks, stamped scrap tags.
status: ready
tags:
- vantarum/faction
- faction/minor
type: faction
values:
- salvage
- ash rights
- proof by residue
wants: Ash rights held, salvage sold, proof by residue kept.
---

# Bone Dust Reclaimers

Bone Dust Reclaimers operates from [[Ash Sieve Yard]] and is represented most often by [[Toma Bone-Dust]].

## Public Face

Wants: Ash rights held, salvage sold, proof by residue kept. Sells: Salvage, evidence, remains, silence.

## Values

- salvage
- ash rights
- proof by residue

## Methods

Gray tarps, bone sieves, ash masks, stamped scrap tags.

## Hidden Info

> [!secret]
> Their best salvage is documentary evidence, not metal.
