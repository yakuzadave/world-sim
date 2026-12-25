---
areas:
- strike map table
- welded door
- pressure map locker
basicInfo: A hidden union room inside an abandoned bolt store where workers plan stoppages,
  escapes, and repairs no one approved.
complexityType: complex
detailType: detailed
export:
  bespoke: true
  voyage: true
factionIds:
- faction.free_coil_union
- faction.helix_furnace_combine
factions:
- '[[Free Coil Union]]'
- '[[Helix Furnace Combine]]'
hiddenFacts:
- audience: gm
  id: fact.union_boltroom.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: The Boltroom has a working pressure map that proves Helix negligence.
  truth: The Boltroom has a working pressure map that proves Helix negligence.
hiddenInfo: The Boltroom has a working pressure map that proves Helix negligence.
id: location.union_boltroom
known: true
name: Union Boltroom
radius: 10
region: '[[Furnace Belt]]'
regionId: region.furnace_belt
status: ready
tags:
- vantarum/location
type: location
visualTags:
- bolt crates
- strike maps
- shared masks
- welded doors
x: -2
y: 0
---

# Union Boltroom

A hidden union room inside an abandoned bolt store where workers plan stoppages, escapes, and repairs no one approved.

## Scene Pressures

- Strike map, welded door, witness network, pressure map locked away.

## Hidden Info

> [!secret]
> The Boltroom has a working pressure map that proves Helix negligence.
