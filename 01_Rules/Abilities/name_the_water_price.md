---
bonus: 1
conditions:
- a toll, lock fee, or shrine offering is being named in front of witnesses and the
  character can answer without raising their voice
cooldown: 2
cooldownScenes: 2
costs:
- morale spent holding the plain face, and the clerk remembers a customer who did
  not flinch
description: Answer a named toll with the exact price the water usually takes, no
  more and no apology.
effectKind: negotiation
export:
  bespoke: true
  voyage: true
id: ability.name_the_water_price
known: true
name: Name the Water Price
origin: claude_draft
prerequisites:
- skill.hold_the_toll_face
promoted: '2026-12-31'
requirements:
- skill.hold_the_toll_face
status: ready
tags:
- vantarum/ability
target: scene
timing: scene
type: ability
---

# Name the Water Price

Answer a named toll with the exact price the water usually takes, no more and no apology.

## Use When

- A lock keeper doubles the toll for an audience and the queue is waiting to see if the crew pays it.
- A shrine warden prices an offering in work, names, or clinic credit, and each price is a different kind of debt.

## Design Notes

Draft content expansion batch eight. The public half of Hold the Toll Face, priced in morale and in being remembered. It settles what the toll is, it does not make the toll fair.
