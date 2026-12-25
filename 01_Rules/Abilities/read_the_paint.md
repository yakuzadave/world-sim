---
bonus: 1
conditions:
- scene pressure
cooldown: 1
cooldownScenes: 1
costs:
- none, failure misreads exit
description: Decode gang tags, maintenance chalk, toll schedules, and crowd posture
  to spot exits and hazards before stepping in.
effectKind: information
export:
  bespoke: true
  voyage: true
id: ability.read_the_paint
known: true
name: Read the Paint
prerequisites:
- attribute.initiative
- skill.hazard_scan
promoted: '2026-12-25'
requirements:
- attribute.initiative
- skill.hazard_scan
status: ready
tags:
- vantarum/ability
- expansion/recon
target: location
timing: before entering
type: ability
---

# Read the Paint

Decode gang tags, maintenance chalk, toll schedules, and crowd posture to spot exits and hazards before stepping in.

## Requirements

- `attribute.initiative`
- `skill.hazard_scan`

## Use When

- Entering contested territory, a toll checkpoint, or an unfamiliar deck.
- Looking for a noncombat route, hidden exit, or the faction that actually owns the room.

## Failure Complications

- Misreading an outdated territory mark
- Drawing the attention of a lookout
- Missing a secondary hazard while focused on the obvious threat
