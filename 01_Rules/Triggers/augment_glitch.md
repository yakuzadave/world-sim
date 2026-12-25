---
armedByDefault: false
conditionKind: scene_event
conditions:
- implant stressed
- bad power surge
- forbidden clinic firmware wakes
cooldownScenes: 2
effects:
- impose a temporary item or focus complication
- invite Sepulcher of Recovered Hands attention
export:
  bespoke: true
  voyage: true
id: trigger.augment_glitch
known: true
name: Augment Glitch
recurring: false
script: create_complication('augment_glitch'); surface_faction('faction.sepulcher_of_recovered_hands')
status: ready
tags:
- vantarum/trigger
- expansion/augment
type: trigger
---

# Augment Glitch

## Conditions

- Implant stressed
- Bad power surge
- Forbidden clinic firmware wakes

## Effects

- Impose a temporary item or focus complication.
- Invite [[Sepulcher of Recovered Hands]] attention.
