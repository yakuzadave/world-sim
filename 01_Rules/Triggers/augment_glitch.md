---
id: trigger.augment_glitch
type: trigger
name: Augment Glitch
status: ready
known: true
conditions:
  - implant stressed
  - bad power surge
  - forbidden clinic firmware wakes
effects:
  - impose a temporary item or focus complication
  - invite Sepulcher of Recovered Hands attention
script: create_complication('augment_glitch'); surface_faction('faction.sepulcher_of_recovered_hands')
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

- Implant stressed
- Bad power surge
- Forbidden clinic firmware wakes

## Effects

- Impose a temporary item or focus complication.
- Invite [[Sepulcher of Recovered Hands]] attention.