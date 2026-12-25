---
armedByDefault: false
conditionKind: scene_event
conditions:
- public scene witnessed
- market lie seeded
- faction humiliation visible
cooldownScenes: 2
effects:
- move a rumor to a new faction
- create a social pressure or opportunity
export:
  bespoke: true
  voyage: true
id: trigger.rumor_spread
known: true
name: Rumor Spread
recurring: true
script: propagate_rumor(); create_opportunity_or_pressure('rumor')
status: ready
tags:
- vantarum/trigger
- expansion/social
type: trigger
---

# Rumor Spread

## Conditions

- Public scene witnessed
- Market lie seeded
- Faction humiliation visible

## Effects

- Move a rumor to a new faction.
- Create a social pressure or opportunity.
