---
bonus: 2
conditions:
- scene pressure
cooldown: 3
cooldownScenes: 3
costs:
- medicae patch or clinic debt
description: Stabilize a patient with ugly tools, incomplete supplies, and no legal
  permission to fail.
effectKind: wound_treatment
export:
  bespoke: true
  voyage: true
id: ability.black_clinic_hands
known: true
name: Black Clinic Hands
prerequisites:
- skill.medicae
- attribute.intellect
requirements:
- skill.medicae
- attribute.intellect
status: ready
tags:
- vantarum/ability
target: patient
timing: rest scene
type: ability
---

# Black Clinic Hands

Stabilize a patient with ugly tools, incomplete supplies, and no legal permission to fail.

## Requirements

- `skill.medicae`
- `attribute.intellect`
