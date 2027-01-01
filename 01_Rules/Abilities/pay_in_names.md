---
bonus: 1
conditions:
- a checkpoint queue is moving and the clerk is taking names, filters, or water as
  toll
cooldown: 2
cooldownScenes: 2
costs:
- one name the crew can spare goes into the gate book, spelled the way the clerk hears
  it
description: Settle a gate toll with a name the crew can afford to lose, and keep
  the heat of the crossing off the names they cannot.
effectKind: clock_prevention
export:
  bespoke: true
  voyage: true
id: ability.pay_in_names
known: true
name: Pay in Names
origin: claude_draft
prerequisites:
- skill.call_the_queue
promoted: '2026-12-31'
requirements:
- skill.call_the_queue
status: ready
tags:
- vantarum/ability
target: party
timing: scene
type: ability
---

# Pay in Names

Settle a gate toll with a name the crew can afford to lose, and keep the heat of the crossing off the names they cannot.

## Use When

- The Shardwind Gate toll comes due in filters the crew needs for the road beyond it, and the clerk will take a name instead.
- A mask check starts matching faces to the gate book and somebody has to be the name that does not match.

## Design Notes

Draft content expansion batch ten. The committed half of Call the Queue, priced in a written name. It prevents the heat a contested crossing would raise, it does not erase the book. The name stays in the gate ledger, and ledgers get read aloud eventually.
