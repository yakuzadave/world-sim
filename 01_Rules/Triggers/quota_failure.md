---
id: trigger.quota_failure
type: trigger
name: Quota Failure
status: draft
known: true
conditions:
  - furnace output falls below declared quota
  - worker accident interrupts a shift
  - safety bleed valve triggers during a negotiation
effects:
  - increase resource.heat by 2
  - introduce Guild of Stamped Mercy attention
  - create or advance a wage claim complication
script: increase_pressure('resource.heat', 2); flag('ledger_attention'); introduce_threat('wage_claim')
recurring: true
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/trigger
  - expansion/foundation
---

# Quota Failure

Use this trigger when furnace labor pressure turns a scene from dangerous work into enforceable debt.

## Conditions

- Furnace output falls below declared quota.
- A worker accident interrupts a shift.
- A safety bleed valve triggers during a negotiation.

## Effects

- Increase `resource.heat` by 2.
- Introduce [[Guild of Stamped Mercy]] attention.
- Create or advance a wage claim complication tied to [[Furnace Wage Guard]].

## Referee Notes

This should create a choice, not a punishment spiral: pay now, sign later, expose the false quota, or make the furnace problem worse while escaping.
