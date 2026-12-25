---
id: vantarum.intake.triggers_12
type: intake
name: Vantarum Triggers Intake
status: draft
known: true
source_batch: trigger_examples_7
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/trigger
---

# Vantarum Triggers Intake

Seven trigger examples received on 2026-12-25. Intake and script safety proposal, not canon changes.

## Inventory

Ready and Voyage export true:

- Heat Spike, trigger.heat_spike, recurring. Conditions: public violence, alarm tripped, checkpoint bypassed. Effects: heat plus 1, Municipal Enclosure attention.
- Toxic Spill, trigger.toxic_spill, recurring, expansion toxicity. Conditions: chemical container breached, sump line ruptured, bad air seal failed. Effects: Chem Resilience or Hazard Scan check, toxicity pressure up.
- Bad Air Bloom, trigger.bad_air_bloom, recurring. Conditions: sealed space, broken vent, chemical fire. Effects: Chem Resilience test, toxicity pressure up.
- Rumor Spread, trigger.rumor_spread, recurring, expansion social. Conditions: public scene witnessed, market lie seeded, faction humiliation visible. Effects: rumor moves to a new faction, social pressure or opportunity created.
- Augment Glitch, trigger.augment_glitch, not recurring, expansion augment. Conditions: chrome implant stressed, bad power surge, forbidden clinic firmware wakes. Effects: temporary item or focus complication, Chrome Sepulcher attention.
- Debt Marker Due, trigger.debt_marker_due, not recurring. Conditions: session start, failed bargain, Ledger Guild clock fills. Effects: debt called in, costly favor offered.

Draft and bespoke only:

- Quota Failure, trigger.quota_failure, recurring, expansion foundation. Conditions: furnace output below declared quota, worker accident interrupts a shift, safety bleed valve triggers during a negotiation. Effects: heat plus 2, Ledger Guild attention, wage claim complication tied to Furnace Wage Guard. Referee notes carry the design intent: create a choice, not a punishment spiral. Pay now, sign later, expose the false quota, or make the furnace problem worse while escaping.

Quota Failure is the fullest note and the template candidate: one intent sentence, conditions, effects with wiki links, referee notes. The ready triggers are thinner than the draft, same pattern as abilities.

## Schema as authored

Fields: id, type, name as human name, status, known, conditions as prose list, effects as prose list, script as a semicolon separated mini language, recurring boolean, export flags, tags. Body repeats conditions and effects.

Script functions seen: increase_pressure with resource ID and amount, call_for_skill with skill ID, surface_faction with faction ID, create_complication with a key, flag with a key, introduce_threat with a key, propagate_rumor with no argument, create_opportunity_or_pressure with a key.

That is a real domain language in embryo. It is also the most dangerous field in the vault so far, because a script string invites eval. Proposal: scripts compile to typed event proposals through an allowlisted function table, never execute as code. Each function maps to one event delta type under adopted defaults. The Director proposes a trigger firing when conditions match fiction, Python validates the compiled events, the Renderer narrates after commit. A trigger is a pre authored event bundle with a fictional tripwire.

## Clock wiring

Heat Spike adds 1 heat. Quota Failure adds 2, which on the adopted ten segment clock can jump a threshold in one move, fitting a labor crisis that turns dangerous work into enforceable debt. Toxic Spill and Bad Air Bloom each add 1 toxicity and call for Chem Resilience, with Hazard Scan as the early warning alternative on Toxic Spill.

Missing piece: threshold triggers. Adopted clocks fire complication at 3, faction or impairment move at 6, crisis at 10. No received trigger is a threshold trigger. Heat Spike is an increment trigger, not the crisis. The vault needs named threshold moves per clock, for example heat at 3 a lookout takes a description, heat at 6 a warrant or patrol pattern changes, heat at 10 enclosure sweep or faction ultimatum, then reset to 6. Toxicity at 3 symptoms, at 6 impairment, at 10 clinic or collapse choice, reset to 6. Without these, thresholds are numbers with no fiction.

Recurring needs a brake. A recurring trigger firing every scene becomes a tax. Proposal: recurring triggers carry a cooldown in scenes and cannot fire twice from the same condition source. Non recurring triggers, Augment Glitch and Debt Marker Due, fire once per campaign state flag, then need a new debt or a new implant to arm again.

## Faction references

Triggers name four factions not yet received: Municipal Enclosure, Chrome Sepulcher, Ledger Guild twice, Furnace Wage Guard. Surface faction effects depend on faction notes existing with wants, leverage, and escalation moves. Until then these IDs dangle, and the validator should report them as referenced gaps, not errors, while sections are still arriving.

Debt Marker Due conditions mix kinds: session start is a schedule, failed bargain is fiction, Ledger Guild clock fills is state. Proposal: conditions get kinds, fictional, state, and schedule, so the runtime knows which agent watches each one. Director watches fiction, Python watches state thresholds, session assembly watches schedule.

## Validator additions proposed

- Script parses against the allowlisted function table. Unknown function is an error, never executed.
- Every ID argument resolves or is reported as a referenced gap by section.
- Pressure amounts are 1 or 2. Larger jumps need a named crisis trigger.
- Recurring triggers declare a cooldown. Non recurring triggers declare the flag that arms them.
- Conditions carry kinds: fictional, state, schedule.
- Draft triggers stay bespoke only, as Quota Failure already obeys.
- Each pressure clock has threshold triggers at 3, 6, and 10 before the clock is used in a campaign.
