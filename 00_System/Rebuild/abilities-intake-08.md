---
id: vantarum.intake.abilities_08
type: intake
name: Vantarum Abilities Intake
status: draft
known: true
source_batch: ability_examples_9
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/ability
---

# Vantarum Abilities Intake

Nine ability examples received on 2026-12-25. Intake and normalization proposal, not canon changes. Adopted defaults from adopted-system-defaults-07.md are the measuring stick.

## Inventory

Ready and Voyage export true, six abilities:

- Jury Rig, ability.jury_rig, bonus 1, cooldown 1, requires attribute.intellect and skill.hazard_scan. Temporary tool from scrap.
- Brace for Impact, ability.brace_for_impact, bonus 1, cooldown 2, requires attribute.toughness and skill.dodge. Reduce incoming physical pressure.
- Heat Dump, ability.heat_dump, bonus 1, cooldown 2, requires skill.heat_sink and resource.heat. Vent heat before it becomes a liability.
- Black Clinic Hands, ability.black_clinic_hands, bonus 2, cooldown 3, requires skill.medicae and attribute.intellect. Stabilize a patient with ugly tools.
- Toxin Flush, ability.toxin_flush, bonus 1, cooldown 3, requires skill.chem_resilience and resource.toxicity. Force bad chems out.
- Iron Nerve, ability.iron_nerve, bonus 1, cooldown 2, requires attribute.cool and resource.morale. Hold ground under public pressure.

Draft and bespoke only, three abilities:

- Read the Paint, ability.read_the_paint, bonus 1, cooldown 1, requires attribute.initiative and skill.hazard_scan. Decode tags, chalk, tolls, and crowd posture.
- Rumor Weave, ability.rumor_weave, bonus 1, cooldown 2, requires skill.savvy_trader and attribute.leadership. Seed a useful falsehood, with a future complication attached.
- Mind Bulwark, ability.mind_bulwark, bonus 1, cooldown 2, requires attribute.willpower and resource.focus. Resist panic and wyrd interference, explicitly not immunity.

All nine are known true, type ability, with exactly two requirements each. Rumor Weave and Mind Bulwark match the held draft list from Expansion Design Notes. Heat Dump and Toxin Flush match the promoted list.

## Schema as authored

Fields: id, type, name, status, known, description, requirements, bonus, cooldown, export flags, tags.

Body depth splits cleanly. Core ready abilities carry description and requirements only. Expansion abilities add Use When, plus Failure Complications, Cost, or Design Notes. Read the Paint is the fullest example and the best template candidate.

One stale note: Heat Dump body still calls itself a draft expansion ability while its status is ready and it was promoted on 2026-04-30. The frontmatter governs, the body line should be retired when the vault is next edited.

## What the examples prove

Requirements come in three pairings: attribute plus skill, skill plus resource, and attribute plus resource. Every ability is anchored to the character sheet in two places, never floating free. That is a strong pattern worth making a validator rule: exactly two requirements, at least one of them a skill or attribute, IDs must resolve.

Bonus and cooldown already form a power curve. Bonus 1 with cooldown 1 is a handy trick, Jury Rig and Read the Paint. Bonus 1 with cooldown 2 or 3 is a pressure valve, Brace, Heat Dump, Iron Nerve, Toxin Flush. Bonus 2 with cooldown 3 is the heavy tool, Black Clinic Hands, and it is rightly about keeping someone alive.

Skills referenced and awaiting their notes: hazard_scan twice, dodge, heat_sink, savvy_trader, medicae, chem_resilience. Attributes referenced: intellect twice, initiative, toughness, leadership, willpower, cool. Resources referenced: heat, toxicity, focus, morale.

## Gaps against adopted defaults

1. Requirements semantics. A resource requirement is ambiguous. Resource.heat on Heat Dump reads as heat must be present to dump. Resource.focus on Mind Bulwark and resource.morale on Iron Nerve read as costs to spend. One field is doing three jobs: prerequisite, cost, and condition.
2. Bonus and cooldown units. Adopted defaults say ability once per scene, twice with a resource cost, bonus worth one severity step or clock segment. Authored cooldowns of 1 to 3 suggest scenes between uses, which is cleaner. Bonus 2 on Black Clinic Hands needs a meaning: two severity steps, a stronger check, or stabilize plus restore.
3. Effect, target, and timing are prose only. Brace for Impact is reactive, Read the Paint is proactive, Rumor Weave is downtime and social, Black Clinic Hands targets another character. The event schema needs those as fields to validate deltas.
4. Failure and cost exist only on expansion abilities. Rumor Weave always attaches a future complication, Toxin Flush can cost noise, time, visible weakness, or antidote debt. Core abilities have no stated failure shape, so the Mechanics agent would improvise one.
5. Heat Dump mixes two heats. Venting stored heat through armor is thermal. Preventing a heat clock advance from official attention is social. Adopted heat is attention, warrants, witnesses, and scrutiny, so the ability needs one primary job.

## Normalization proposal

Keep authored fields for export. Add bespoke fields beside them:

```yaml
timing: reactive
target: self
effect:
  kind: severity_reduction
  family: physical
  amountFromBonus: true
costs:
  resources:
    stamina: 1
conditions:
  - incoming_physical_pressure
failure:
  complications:
    - knocked_prone
    - gear_damage
```

Requirement split:

- prerequisites: attributes and skills that unlock the ability
- costs: resources spent on use
- conditions: states that must be true, such as heat clock above zero

Cooldown interpretation: scenes before reuse. Cooldown 1 means once per scene. Cooldown 2 or 3 means the ability sits out that many scenes, or fires early at a resource cost and a complication. Bonus interpretation: severity steps, clock segments, or check strength, declared by effect kind. Black Clinic Hands bonus 2 then means stabilize and restore 1 wound, or prevent 2 severity on a dying patient, Dave's pick at playtest.

Per ability event mapping under adopted defaults:

- Jury Rig: creates a temporary tool item for the scene, costs stamina or focus 1, failure is the tool breaking at the worst moment.
- Read the Paint: discovers suspected facts about exits, hazards, and ownership. Failure complications as authored, with heat advancing 1 if a lookout notices.
- Brace for Impact: reactive, reduces physical severity by bonus, costs stamina 1.
- Heat Dump: prevents one heat advance or reduces heat by bonus, only with plausible infrastructure, gear, or crowd cover. Thermal venting becomes fictional color, attention is the mechanic.
- Rumor Weave: creates a suspected false fact in campaign state, moves faction standing, and schedules a future complication event. Heat risk if traced.
- Mind Bulwark: reactive, reduces focus or morale severity by bonus, costs focus 1, never immunity, exactly as its design note demands.
- Black Clinic Hands: targets another character, stabilizes against death return, bonus 2 as above, costs supplies and possibly clinic debt or toxicity exposure.
- Toxin Flush: reduces toxicity by bonus, costs stamina 1 and time, failure complications as authored.
- Iron Nerve: reactive, prevents morale severity by bonus in public pressure, costs morale only if it fires early inside cooldown, so nerve is not spent to prove nerve.

## Validator additions proposed

- Exactly two requirements, all IDs resolve, at least one attribute or skill.
- Draft abilities are bespoke only. All three draft examples already obey this.
- Bonus above 1 requires cooldown 3 or a stated cost. Black Clinic Hands already obeys this.
- Every ability declares timing, target, effect kind, and at least one failure complication before promotion to ready.
- Clock abilities name the clock and whether they prevent an advance or reduce segments. Prevention and reduction are different prices.

## Template recommendation

Promote the Read the Paint body shape as the ability template: description, requirements, Use When, Cost, Failure Complications, Design Notes. Core abilities get backfilled at promotion review, not in a bulk rewrite. Expansion abilities already carry most of it.
