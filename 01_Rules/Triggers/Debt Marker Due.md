---
conditions:
- session start
- failed bargain
- Ledger Guild clock fills
effects:
- call in a debt
- offer a costly favor
export:
  bespoke: true
  voyage: true
id: trigger.debt_marker_due
known: true
name: Debt Marker Due
recurring: false
script: surface_faction('faction.ledger_guild'); create_complication('debt_marker')
status: ready
tags:
- vantarum/trigger
type: trigger
---

# Debt Marker Due

## Conditions

- session start
- failed bargain
- Ledger Guild clock fills

## Effects

- call in a debt
- offer a costly favor
