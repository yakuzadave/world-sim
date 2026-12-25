---
armedByDefault: false
conditionKind: scene_event
conditions:
- public violence
- alarm tripped
- checkpoint bypassed
cooldownScenes: 2
effects:
- increase resource.heat by 1
- introduce Municipal Enclosure attention
export:
  bespoke: true
  voyage: true
id: trigger.heat_spike
known: true
name: Heat Spike
recurring: true
script: increase_pressure('resource.heat', 1); flag('municipal_attention')
status: ready
tags:
- vantarum/trigger
type: trigger
---

# Heat Spike

## Conditions

- public violence
- alarm tripped
- checkpoint bypassed

## Effects

- increase resource.heat by 1
- introduce Municipal Enclosure attention
