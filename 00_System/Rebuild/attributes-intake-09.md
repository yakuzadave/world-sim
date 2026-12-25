---
id: vantarum.intake.attributes_09
type: intake
name: Vantarum Attributes Intake
status: draft
known: true
source_batch: attribute_examples_10
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/attribute
---

# Vantarum Attributes Intake

Ten attribute examples received on 2026-12-25. Intake plus one correction to the adopted resource formula, flagged for Dave and approved by him the same day.

## Inventory

All ten are status ready, known true, Voyage and bespoke export true, default value 3, low threshold 2, max starting value 5, modifier amount 1.

- Movement, attribute.movement, short Mv, modifies stamina. Speed, footwork, climbing, bad terrain.
- Weapon Skill, attribute.weapon_skill, short WS, modifies stamina. Close quarters control, melee timing, weapon discipline.
- Ballistic Skill, attribute.ballistic_skill, short BS, modifies focus. Aim, firing discipline, ranged pressure.
- Strength, attribute.strength, short S, modifies stamina. Force, hauling, grappling, leverage.
- Toughness, attribute.toughness, short T, modifies wounds. Resilience, shock resistance, bodily grit.
- Initiative, attribute.initiative, short I, modifies focus. Reaction speed, threat recognition, first movement.
- Attacks, attribute.attacks, short A, modifies stamina. Follow through, tempo, pressure in a fight.
- Cool, attribute.cool, short Cl, modifies morale. Nerve under fire, composure, panic resistance.
- Willpower, attribute.willpower, short WP, modifies focus. Mental resistance, stubbornness, psychic discipline.
- Intellect, attribute.intellect, short Int, modifies focus. Analysis, technical reasoning, memory, diagnosis.

Missing from this batch, two of the twelve named in Attribute Settings: wounds and leadership. Their resource links are already known from settings, wounds to the wounds resource and leadership to morale. Short names are not yet seen.

## Schema as authored

Fields: id, type, name as machine key, displayName as human name, shortName, status, known, defaultValue, lowThreshold, maxStartingValue, modifierAmount, modifiesResource as wiki link, modifiesResourceId as stable ID, export flags, tags. Body is one sentence of definition.

Two notes. Name carries the machine key here, while Schema Notes baseline puts the human name in name. DisplayName resolves it in practice, but the validator should state which convention governs per type, since duplicate type and name checks depend on it. And the relationship pair pattern is followed exactly: wiki link for humans, ID for machines, on every note.

Low attribute traits live in Attribute Settings, not on the attribute notes. High attribute traits do not exist yet. A character at 5 in an attribute should read as distinctly as one at 2 or below, especially for NPC generation and the Director agent.

## Correction: resource contributors are not pairs

Adopted defaults assumed each resource is fed by a pair of attributes, based on the eight modifiers listed in Attribute Settings. The attribute notes widen the picture:

- Stamina contributors: movement, weapon_skill, strength, attacks. Four attributes.
- Focus contributors: ballistic_skill, initiative, willpower, intellect. Four attributes.
- Wounds contributors: toughness, plus wounds from settings. Two attributes.
- Morale contributors: cool, plus leadership from settings. Two attributes.

The thematic logic is sound. Stamina is physical exertion and combat tempo. Focus is aim, reaction, and mental discipline. Wounds is durability. Morale is nerve and command.

Proposed amendment, preserving the approved outcome: resource maximum equals 4 plus the average of all contributing attributes, rounded down. At starting value 3 across the board, every track is still 7, exactly as approved. A combat heavy character who raises weapon_skill, attacks, and strength grows stamina faster than a face grows morale, which is the right shape. Summing contributors instead would start stamina and focus at 12 against wounds and morale at 6, breaking the approved severity ladder.

Approved by Dave on 2026-12-25 and applied to adopted-system-defaults-07.md.

## Point buy shape

Starting value 3 on twelve attributes, 8 starting points, max starting value 5, low threshold 2. Unstated: minimum value, whether lowering an attribute refunds points, and what a point costs above 3.

Proposal: values range 1 to 5 at creation. Lowering to 2 or 1 refunds 1 point each and attaches a low trait from settings, so a weakness is bought with fiction, not just arithmetic. Raising to 4 costs 1, raising to 5 costs 2 total from 3, so a starting 5 is a signature. With 8 points, a typical build raises four attributes to 4 and one to 5, or spreads wider and takes a low trait for room.

Check meaning under adopted defaults: attribute value is the base for checks, skills add, ability bonus adds severity steps or clock segments. Attribute 2 or below triggers the low trait as a complication source. Attribute 5 should trigger a high trait as a spotlight source, to be authored per attribute.

## Validator additions proposed

- Attribute name convention stated per type, machine key in name plus displayName, or human name in name. One rule, checked.
- Every attribute modifies exactly one resource, link and ID agree, modifier amount present.
- Resource contributor list in settings and attribute notes must match. The current mismatch, eight modifiers in settings against twelve contributors across notes, is exactly the drift this check exists to catch.
- Short names unique across attributes.
- Low trait present for every attribute, high trait present before an attribute is used for NPC generation at value 5.

## Referenced and missing

Wounds and leadership attribute notes. Resource notes for stamina, focus, wounds, and morale. Skill notes, now the largest referenced gap after abilities and attributes both point at them.
