---
id: trigger.augment_glitch
type: trigger
name: Augment Glitch
status: ready
known: true
conditions:
  - chrome implant stressed
  - bad power surge
  - forbidden clinic firmware wakes
effects:
  - impose a temporary item or focus complication
  - invite Chrome Sepulcher attention
script: create_complication('augment_glitch'); surface_faction('faction.chrome_sepulcher')
recurring: false
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/trigger
  - expansion/augment
---

# Augment Glitch

## Conditions

- Chrome implant stressed
- Bad power surge
- Forbidden clinic firmware wakes

## Effects

- Impose a temporary item or focus complication.
- Invite [[Chrome Sepulcher]] attention.