---
areas:
- lock gates
- toll bell
- ration ledger
basicInfo: Lock gates where sump traffic pays in names, filters, or silence.
complexityType: complex
detailType: detailed
export:
  bespoke: true
  voyage: true
factionIds:
- faction.gravewater_kin
- faction.municipal_enclosure
factions:
- '[[Gravewater Kin]]'
- '[[Municipal Enclosure]]'
hiddenFacts:
- audience: gm
  id: fact.gravewater_lock.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Lock level logs are edited before Enclosure inspection.
  truth: Lock level logs are edited before Enclosure inspection.
hiddenInfo: Lock level logs are edited before Enclosure inspection.
id: location.gravewater_lock
known: true
name: Gravewater Lock
origin: claude_draft
promoted: '2026-12-25'
radius: 10
region: '[[Gravewater Sump]]'
regionId: region.gravewater_sump
status: ready
tags:
- vantarum/location
type: location
visualTags:
- fog lamps
- bone charms
- black boats
- hook poles
x: -3
y: -2
---

# Gravewater Lock

Lock gates where sump traffic pays in names, filters, or silence.

## Scene Pressures
Access, tolls, witnesses, and who profits if crew waits.

## Hidden Info
> [!secret]
> Lock level logs are edited before Enclosure inspection.
