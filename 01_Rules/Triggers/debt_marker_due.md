---
armedByDefault: false
conditionKind: scene_event
conditions:
- session start
- failed bargain
- Guild of Stamped Mercy clock fills
cooldownScenes: 2
effects:
- call in a debt
- offer a costly favor
export:
  bespoke: true
  voyage: true
id: trigger.debt_marker_due
known: true
name: Debt Marker Due
recurring: false
script: surface_faction('faction.guild_of_stamped_mercy'); create_complication('debt_marker')
status: ready
tags:
- vantarum/trigger
type: trigger
---

# Debt Marker Due

## Conditions

- session start
- failed bargain
- Guild of Stamped Mercy clock fills

## Effects

- call in a debt
- offer a costly favor
