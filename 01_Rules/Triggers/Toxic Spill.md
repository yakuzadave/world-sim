---
id: trigger.toxic_spill
type: trigger
name: Toxic Spill
status: ready
known: true
conditions:
  - chemical container breached
  - sump line ruptured
  - bad-air seal failed
effects:
  - call for Chem Resilience or Hazard Scan
  - increase resource.toxicity pressure
script: call_for_skill('skill.chem_resilience'); increase_pressure('resource.toxicity', 1)
recurring: true
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/trigger
  - expansion/toxicity
---

# Toxic Spill

## Conditions

- Chemical container breached
- Sump line ruptured
- Bad-air seal failed

## Effects

- Call for [[Chem Resilience]] or [[Hazard Scan]].
- Increase `resource.toxicity` pressure.