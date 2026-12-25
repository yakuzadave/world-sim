---
aliases:
- ability.iron_nerve
bonus: 1
conditions:
- resource.morale
cooldown: 2
cooldownScenes: 2
costs:
- morale only if fired early in cooldown
description: Hold your ground under threat, humiliation, alarm, or public pressure
  when most people flinch.
effectKind: morale_hold
export:
  bespoke: true
  voyage: true
formerName: Iron Nerve
id: ability.stand_for_the_bell
known: true
name: Stand for the Bell
prerequisites:
- attribute.cool
requirements:
- attribute.cool
- resource.morale
status: ready
tags:
- vantarum/ability
target: crew
timing: reaction
type: ability
---

# Stand for the Bell

Hold your ground under threat, humiliation, alarm, or public pressure when most people flinch.

## Requirements

- `attribute.cool`
- `resource.morale`
