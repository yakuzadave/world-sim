---
bonus: 1
conditions:
- resource.toxicity
cooldown: 3
cooldownScenes: 3
costs:
- stamina 1, ugly timing
description: Force bad chems out of the body with purgatives, breath discipline, and
  ugly timing.
effectKind: clock_reduction
export:
  bespoke: true
  voyage: true
id: ability.toxin_flush
known: true
name: Toxin Flush
prerequisites:
- skill.chem_resilience
requirements:
- skill.chem_resilience
- resource.toxicity
status: ready
tags:
- vantarum/ability
- expansion/toxicity
target: self
timing: scene
type: ability
---

# Toxin Flush

Force bad chems out of the body with purgatives, breath discipline, and ugly timing.

## Use When

- A toxin or bad-air pressure would create a lasting complication.
- The character has time to cough, bleed, sweat, or dose the poison out.

## Failure Complications

- Noise
- Lost time
- Visible weakness
- A debt to whoever supplied the antidote
