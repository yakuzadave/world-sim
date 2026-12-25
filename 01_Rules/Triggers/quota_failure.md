---
armedByDefault: false
conditionKind: scene_event
conditions:
- furnace output falls below declared quota
- worker accident interrupts a shift
- safety bleed valve triggers during a negotiation
cooldownScenes: 2
effects:
- increase resource.heat by 2
- introduce Guild of Stamped Mercy attention
- create or advance a wage claim complication
export:
  bespoke: true
  voyage: true
id: trigger.quota_failure
known: true
name: Quota Failure
promoted: '2026-12-25'
recurring: true
script: increase_pressure('resource.heat', 2); flag('ledger_attention'); introduce_threat('wage_claim')
status: ready
tags:
- vantarum/trigger
- expansion/foundation
type: trigger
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
