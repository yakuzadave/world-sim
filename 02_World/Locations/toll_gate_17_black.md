---
areas:
- toll queue
- evidence locker
- shock maul rack
basicInfo: Checkpoint where Redmarket traffic learns the price of movement.
complexityType: complex
detailType: detailed
export:
  bespoke: true
  voyage: true
factionIds:
- faction.municipal_enclosure
- faction.chain_choir
factions:
- '[[Municipal Enclosure]]'
- '[[Chain Choir]]'
hiddenFacts:
- audience: gm
  id: fact.toll_gate_17_black.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Bribe ledger copies pass through gate evidence locker.
  truth: Bribe ledger copies pass through gate evidence locker.
hiddenInfo: Bribe ledger copies pass through gate evidence locker.
id: location.toll_gate_17_black
known: true
name: Toll Gate 17-Black
origin: claude_draft
promoted: '2026-12-25'
radius: 10
region: '[[Redmarket]]'
regionId: region.redmarket
status: ready
tags:
- vantarum/location
type: location
visualTags:
- permit seals
- shock mauls
- bad lamps
- numbered gates
x: 0
y: -1
---

# Toll Gate 17-Black

Checkpoint where Redmarket traffic learns the price of movement.

## Scene Pressures
Access, tolls, witnesses, and who profits if crew waits.

## Hidden Info
> [!secret]
> Bribe ledger copies pass through gate evidence locker.
