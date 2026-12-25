---
armedByDefault: false
conditionKind: scene_event
conditions:
- sealed space
- broken vent
- chemical fire
cooldownScenes: 2
effects:
- test Chem Resilience
- increase toxicity pressure
export:
  bespoke: true
  voyage: true
id: trigger.bad_air_bloom
known: true
name: Bad Air Bloom
recurring: true
script: call_for_skill('skill.chem_resilience'); increase_pressure('resource.toxicity',
  1)
status: ready
tags:
- vantarum/trigger
type: trigger
---

# Bad Air Bloom

## Conditions

- sealed space
- broken vent
- chemical fire

## Effects

- test Chem Resilience
- increase toxicity pressure
