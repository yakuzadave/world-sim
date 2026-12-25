---
bonus: 1
conditions:
- resource.heat
cooldown: 2
cooldownScenes: 2
costs:
- heat clock does not rise from this scene
description: Vent stored heat through armor, coolant tabs, or furnace-worker pacing
  before it becomes a scene-ending liability.
effectKind: clock_prevention
export:
  bespoke: true
  voyage: true
id: ability.heat_dump
known: true
name: Heat Dump
prerequisites:
- skill.heat_sink
requirements:
- skill.heat_sink
- resource.heat
status: ready
tags:
- vantarum/ability
- expansion/heat
target: self
timing: scene
type: ability
---

# Heat Dump

Vent stored heat through armor, coolant tabs, or furnace-worker pacing before it becomes a scene-ending liability.

## Use When

- A heat clock would advance because of exertion, furnace proximity, or official attention.
- The character has a plausible way to dump heat into infrastructure, gear, or crowd cover.

## Design Notes

Draft expansion ability for heat pressure play.
