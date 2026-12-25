---
cannotLose: Bribe ledger found in spoiled medicine locker.
demand: Checkpoint order without audit of evidence lockers.
export:
  bespoke: true
  voyage: true
faction: '[[Municipal Enclosure]]'
factionId: faction.municipal_enclosure
hiddenFacts:
- audience: gm
  id: fact.marshal_drem.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Drem's bribe ledger is hidden in an evidence locker marked as spoiled
    medicine.
  truth: Drem's bribe ledger is hidden in an evidence locker marked as spoiled medicine.
hiddenInfo: Drem's bribe ledger is hidden in an evidence locker marked as spoiled
  medicine.
id: npc.marshal_drem
known: true
location: '[[Toll Gate 17-Black]]'
locationId: location.toll_gate_17_black
name: Marshal Drem
role: checkpoint marshal
status: ready
tags:
- vantarum/npc
tell: Shock maul tapped twice before permits are asked for.
type: npc
---

# Marshal Drem

Marshal Drem is a checkpoint marshal tied to [[Municipal Enclosure]] and usually found near [[Toll Gate 17-Black]].

## At The Table

Demand: Checkpoint order without audit of evidence lockers.
Tell: Shock maul tapped twice before permits are asked for.
Cannot afford to lose: Bribe ledger found in spoiled medicine locker.

## Hidden Info

> [!secret]
> Drem's bribe ledger is hidden in an evidence locker marked as spoiled medicine.
