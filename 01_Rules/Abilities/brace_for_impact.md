---
bonus: 1
conditions:
- scene pressure
cooldown: 2
cooldownScenes: 2
costs:
- stamina 1
description: Reduce the cost of one incoming physical pressure by bracing, rolling,
  or catching the force on armor and muscle.
effectKind: severity_reduction
export:
  bespoke: true
  voyage: true
id: ability.brace_for_impact
known: true
name: Brace for Impact
prerequisites:
- attribute.toughness
- skill.dodge
requirements:
- attribute.toughness
- skill.dodge
status: ready
tags:
- vantarum/ability
target: self
timing: reaction
type: ability
---

# Brace for Impact

Reduce the cost of one incoming physical pressure by bracing, rolling, or catching the force on armor and muscle.

## Requirements

- `attribute.toughness`
- `skill.dodge`
