---
id: vantarum.intake.resources_10
type: intake
name: Vantarum Resources Intake
status: draft
known: true
source_batch: resource_examples_6
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/resource
---

# Vantarum Resources Intake

Six resource examples received on 2026-12-25: the four character resources plus heat and toxicity. Intake plus a reconciliation where authored values differed from adopted defaults, approved by Dave the same day.

## Inventory

Character resources, resourceClass character_resource, initial value 4, max value 4, gain per level 1:

- Wounds, resource.wounds, color red, isHealth true, recharge rate 0, rest recharge multiplier 0. Real physical harm only.
- Stamina, resource.stamina, color amber, recharge rate 1, rest multiplier 3. Breath, exertion, movement pressure, muscle strain.
- Morale, resource.morale, color blue, recharge rate 1, rest multiplier 2. Nerve, composure, courage under threat or humiliation.
- Focus, resource.focus, color purple, recharge rate 1, rest multiplier 2. Mental bandwidth, technical concentration, resistance to wyrd pressure.

Pressure clocks, resourceClass pressure_clock, initial value 0, max value 10, gain per level 0, recharge 0, rest multiplier 0:

- Heat, resource.heat, color rose. Official attention, alarms, warrants, patrol response, faction scrutiny.
- Toxicity, resource.toxicity, color green. Poison load, chemical exposure, sump contamination.

All six are status ready, known true, Voyage and bespoke export true. Colors are authored per resource, ready for UI and canvas work.

## What the notes settle

Resource class is explicit. Character resources belong to a character and grow per level. Pressure clocks belong to the campaign situation, start empty, and never recharge passively. That confirms the adopted reading of heat and toxicity as referee owned clocks, and gives it a schema field.

Wounds discipline is stated on every note. Wounds are reserved for real physical harm: bullets, blades, burns, crushing force, toxin injury, blood loss, severe falls, mauling, trauma threatening survival. Not fatigue, fear, confusion, social pressure, or exertion. Other resources absorb injury only when the referee explicitly converts harm into that pressure. That conversion rule should be an event type with a stated reason, not a silent agent choice.

Recovery shape is authored. Stamina recovers fastest at rest, morale and focus slower, wounds not at all without treatment, pressure clocks never on their own. That is a clean economy: breath comes back, nerve and clarity take a scene, bodies need care and debt, attention and poison need deliberate relief.

## Reconciliation with adopted defaults

Three authored values differ from defaults Dave approved before these notes arrived:

1. Character track size. Adopted: maximum 4 plus average of contributing attributes, giving 7 at starting attributes. Authored: max value 4, initial value 4, gain 1 per level. These reconcile if authored maxValue is the base before attribute contribution: base 4 is already the first term of the adopted formula. Read that way, nothing changes at creation, and gainPerLevel adds 1 to maximum per character level on top.
2. Pressure clock size. Adopted: six segments, thresholds at 2, 4, and 6, reset to 3 after crisis. Authored: max value 10. Proposed rescale preserving shape: thresholds at 3 complication, 6 faction or impairment move, 10 crisis, reset to 6 after crisis. Ten segments give finer grain for heat, where a witness, a warrant, and a patrol are different steps.
3. Wounds recovery. Adopted: rest scene restores wounds by 1 with care or supplies. Authored: recharge 0 and rest multiplier 0. Proposed correction: rest alone restores no wounds. Treatment restores wounds, through Black Clinic Hands, clinic care at a debt price, or supplies spent in a rest scene. Care is the mechanism, rest is only the occasion.

Recovery rates under the adopted track of 7: recharge rate 1 per scene of downtime, rest scene multiplies it. Stamina restores 3 at rest, morale and focus restore 2, wounds restore 0 without treatment, heat and toxicity restore 0 without relief actions such as Heat Dump, Toxin Flush, lying low, filters, or clinic care. Adopted full restore for stamina and focus at rest would overrun these authored rates, so authored rates should govern.

Approved by Dave on 2026-12-25 and applied to adopted-system-defaults-07.md.

## Schema notes

Fields: id, type, name as machine key, status, known, color, initialValue, maxValue, gainPerLevel, rechargeRate, restRechargeMultiplier, isHealth, resourceClass, export flags, tags.

Missing fields worth adding in the bespoke layer: contributors list on character resources, so the formula reads from the resource note instead of only from attribute notes; thresholds list on pressure clocks; relief actions on pressure clocks; and a conversion rule reference for referee harm conversion.

Validator additions proposed:

- Resource class is character_resource or pressure_clock, no third value without a design note.
- Exactly one resource has isHealth true. Wounds holds it.
- Pressure clocks start at 0, gain per level 0, recharge 0. Any exception states a reason.
- Character resource contributors in the resource note and modifiesResourceId across attribute notes must agree.
- Colors unique across resources, since UI and canvas work will lean on them.

## Ability links confirmed

Heat Dump and Toxin Flush now have their clock notes. Iron Nerve spends or protects morale, Mind Bulwark focus, Brace for Impact protects stamina and wounds, Black Clinic Hands is the wounds recovery route the authored recharge rates demand. The ability set and resource set fit together with no orphans.
