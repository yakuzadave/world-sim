---
baseLocation: '[[Union Boltroom]]'
baseLocationId: location.union_boltroom
conflictIds:
- faction.helix_furnace_combine
- faction.guild_of_stamped_mercy
- faction.white_tile_houses
conflicts:
- '[[Helix Furnace Combine]]'
- '[[Guild of Stamped Mercy]]'
- '[[The White Tile Houses]]'
escalation: Heat 3 shift song verse changed, heat 6 boltroom doors welded, heat 10
  strike declared.
export:
  bespoke: true
  voyage: true
factionType: major
hiddenFacts:
- audience: gm
  id: fact.free_coil_union.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: They have proof Helix falsified pressure data before three worker deaths.
  truth: They have proof Helix falsified pressure data before three worker deaths.
hiddenInfo: They have proof Helix falsified pressure data before three worker deaths.
id: faction.free_coil_union
known: true
leader: '[[Coil Mother Jan]]'
leaderId: npc.coil_mother_jan
name: Free Coil Union
sells: Repair crews, strike cover, pressure maps.
signature: Copper coil pins, shared masks, strike maps, welded doors.
status: ready
tags:
- vantarum/faction
- faction/major
type: faction
values:
- worker survival
- repair truth
- shared leverage
wants: Workers alive, repair truth public, leverage shared.
---

# Free Coil Union

Free Coil Union operates from [[Union Boltroom]] and is represented most often by [[Coil Mother Jan]].

## Public Face

Wants: Workers alive, repair truth public, leverage shared. Sells: Repair crews, strike cover, pressure maps.

## Values

- worker survival
- repair truth
- shared leverage

## Methods

Copper coil pins, shared masks, welded doors, witness networks.

## Hidden Info

> [!secret]
> They have proof Helix falsified pressure data before three worker deaths.
