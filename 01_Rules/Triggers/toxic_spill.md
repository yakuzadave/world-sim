---
armedByDefault: false
conditionKind: scene_event
conditions:
- chemical container breached
- sump line ruptured
- bad-air seal failed
cooldownScenes: 2
effects:
- call for Chem Resilience or Hazard Scan
- increase resource.toxicity pressure
export:
  bespoke: true
  voyage: true
id: trigger.toxic_spill
known: true
name: Toxic Spill
recurring: true
script: call_for_skill('skill.chem_resilience'); increase_pressure('resource.toxicity',
  1)
status: ready
tags:
- vantarum/trigger
- expansion/toxicity
type: trigger
---

# Toxic Spill

## Conditions

- Chemical container breached
- Sump line ruptured
- Bad-air seal failed

## Effects

- Call for [[Chem Resilience]] or [[Hazard Scan]].
- Increase `resource.toxicity` pressure.
