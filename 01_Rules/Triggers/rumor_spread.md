---
id: trigger.rumor_spread
type: trigger
name: Rumor Spread
status: ready
known: true
conditions:
  - public scene witnessed
  - market lie seeded
  - faction humiliation visible
effects:
  - move a rumor to a new faction
  - create a social pressure or opportunity
script: propagate_rumor(); create_opportunity_or_pressure('rumor')
recurring: true
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/trigger
  - expansion/social
---

# Rumor Spread

## Conditions

- Public scene witnessed
- Market lie seeded
- Faction humiliation visible

## Effects

- Move a rumor to a new faction.
- Create a social pressure or opportunity.