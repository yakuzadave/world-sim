---
bonus: 1
conditions:
- a toll, fee, or fine is being charged
cooldown: 2
cooldownScenes: 2
costs:
- the negotiation takes the scene and witnesses remember the haggling
description: Read a gate ledger upside down, know which stamp is current, and name
  the exact fee before the collector names a larger one.
effectKind: negotiation
export:
  bespoke: true
  voyage: true
id: ability.count_the_tolls
known: true
name: Count the Tolls
origin: claude_draft
prerequisites:
- skill.savvy_trader
promoted: '2026-12-27'
requirements:
- skill.savvy_trader
status: ready
tags:
- vantarum/ability
target: other
timing: scene
type: ability
---

# Count the Tolls

Read a gate ledger upside down, know which stamp is current, and name the exact fee before the collector names a larger one.

## Use When

- A toll, fee, or fine is quoted above the posted rate.
- The character carries proof of a prior payment, such as a toll receipt book.

## Design Notes

Draft content expansion batch two. Pays for itself in scrip, costs standing with collectors who prefer round numbers.
