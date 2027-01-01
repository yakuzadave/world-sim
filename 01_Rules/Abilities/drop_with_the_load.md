---
bonus: 1
conditions:
- a counterweight, quota cage, or loaded skip is already moving and the character
  can step on without stopping it
cooldown: 2
cooldownScenes: 2
costs:
- stamina spent holding still under load, and the lift crew remembers a weight that
  breathed
description: Step onto a moving counterweight and arrive one level down uncounted,
  so long as the load never stops.
effectKind: movement
export:
  bespoke: true
  voyage: true
id: ability.drop_with_the_load
known: true
name: Drop with the Load
origin: claude_draft
prerequisites:
- skill.ride_the_counterweight
promoted: '2026-12-31'
requirements:
- skill.ride_the_counterweight
status: ready
tags:
- vantarum/ability
target: self
timing: scene
type: ability
---

# Drop with the Load

Step onto a moving counterweight and arrive one level down uncounted, so long as the load never stops.

## Use When

- The wage tally cage is the only way down and the queue at its gate is being counted by name.
- A quota siren starts mid drop and stopping would leave the character hanging in front of the whole gallery.

## Design Notes

Draft content expansion batch nine. The committed half of Ride the Counterweight, priced in stamina and in being remembered by the lift crew. It changes which level you arrive on, it does not change what the tally says you owe.
