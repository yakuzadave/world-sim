---
baseLocation: '[[Furnace Nine]]'
baseLocationId: location.furnace_nine
conflictIds:
- faction.free_coil_union
- faction.second_voices
- faction.bone_dust_reclaimers
- faction.chain_choir
conflicts:
- '[[Free Coil Union]]'
- '[[The Second Voices]]'
- '[[Bone Dust Reclaimers]]'
- '[[Chain Choir]]'
escalation: Heat 3 description taken, heat 6 warrant pattern, heat 10 enclosure sweep.
export:
  bespoke: true
  voyage: true
factionType: major
hiddenFacts:
- audience: gm
  id: fact.helix_furnace_combine.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Their production ledgers are failing faster than the public records
    admit.
  truth: Their production ledgers are failing faster than the public records admit.
hiddenInfo: Their production ledgers are failing faster than the public records admit.
id: faction.helix_furnace_combine
known: true
leader: '[[Marta Helix]]'
leaderId: npc.marta_helix
name: Helix Furnace Combine
sells: Heat, furnace work, industrial protection.
signature: Red-black furnace seals, heat-scarred enforcers, production ledgers.
status: ready
tags:
- vantarum/faction
- faction/major
type: faction
values:
- furnace output
- worker discipline
- industrial control
wants: Furnaces fed, quotas met, labor disciplined.
---

# Helix Furnace Combine

Helix Furnace Combine operates from [[Furnace Nine]] and is represented most often by [[Marta Helix]].

## Public Face

Wants: Furnaces fed, quotas met, labor disciplined. Sells: Heat, furnace work, industrial protection.

## Values

- furnace output
- worker discipline
- industrial control

## Methods

Production ledgers, heat scarred enforcers, quota pressure.

## Hidden Info

> [!secret]
> Their production ledgers are failing faster than the public records admit.
