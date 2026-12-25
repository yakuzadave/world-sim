---
id: vantarum.intake.skills_11
type: intake
name: Vantarum Skills Intake
status: draft
known: true
source_batch: skill_examples_9
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/skill
---

# Vantarum Skills Intake

Nine skill examples received on 2026-12-25. Intake and check model proposal, not canon changes.

## Inventory

All nine are status ready, known true, Voyage and bespoke export true, startingItems empty.

Combat skills, skillType combat:

- Overwatch, skill.overwatch, attribute ballistic_skill. Hold a firing line, cover an ally, punish exposed movement.
- Dodge, skill.dodge, attribute initiative. Move before harm lands, read the muzzle shift.

Utility skills, skillType utility, with domain tags carrying the real flavor:

- Heat Sink, skill.heat_sink, attribute toughness, tag skill/hazard. Vent body heat, pace exertion, survive furnace districts.
- Chem Resilience, skill.chem_resilience, attribute toughness, tag skill/hazard. Endure fumes, purge toxins, identify dose symptoms.
- Clamber, skill.clamber, attribute movement, tag skill/agility. Ladders, ducts, scaffold, cable bundles, gantries.
- Lie Low, skill.lie_low, attribute cool, tag skill/stealth. Disappear into work crowds and bureaucratic noise until heat passes.
- Savvy Trader, skill.savvy_trader, attribute leadership, tag skill/social. Read prices, spot desperation, judge counterfeit goods.
- Medicae, skill.medicae, attribute intellect, tag skill/medical. Patch bleeding, identify bad chems, stabilize broken bodies.
- Hazard Scan, skill.hazard_scan, attribute intellect, tag skill/technical. Read warning signs, gauges, cable hum, chemical color.

## Schema as authored

Fields: id, type, name as human name, status, known, attribute as machine key, attributeId as stable ID, skillType, startingItems, export flags, tags. Body is one description sentence plus a Use When section.

Notes:

- Name convention flips again. Skills and abilities put the human name in name. Attributes and resources put the machine key in name with displayName or no display field. The validator needs a per type convention table, as flagged in attributes intake.
- Attribute relationship is machine key plus ID, no wiki link. Attribute notes used wiki link plus ID for resources. Two relationship styles in one vault. Proposal: standardize on wiki link plus ID everywhere for human navigation, keep machine key as a derived export field.
- StartingItems exists on every skill and is empty on every example. The field promises skill granted kit. Either some skills should grant items, medicae patches for Medicae and filter canisters for Chem Resilience being obvious candidates, or the field is Voyage residue to retire.
- Use When is identical boilerplate on all nine: obstacle matches procedure, failure creates pressure, training matters more than luck. True, and useless for telling skills apart. Per skill Use When and Failure Complications, following the Read the Paint ability template, would make these notes do referee work.

## Ability triangle check

Skills received close every skill reference from the ability batch: hazard_scan, dodge, heat_sink, savvy_trader, medicae, chem_resilience. No dangling skill IDs remain from abilities.

Alignment between ability requirements and skill attributes splits two ways. Aligned: Jury Rig intellect with Hazard Scan intellect, Rumor Weave leadership with Savvy Trader leadership, Black Clinic Hands intellect with Medicae intellect. Crossed: Brace for Impact toughness with Dodge initiative, Read the Paint initiative with Hazard Scan intellect. Heat Dump and Toxin Flush require their hazard skills plus the clock resource, and both hazard skills sit on toughness, which ties furnace and sump survival to bodily grit.

Crossed requirements look deliberate. They stop one attribute from owning a whole build and reward breadth. Worth stating as a design rule so future abilities cross on purpose rather than by drift.

New skills with no ability yet: Overwatch, Clamber, Lie Low. Lie Low is the heat relief skill the adopted clock rules assumed, lying low for a scene to relieve heat. It deserves an ability or a stated clock effect: successful Lie Low in a crowd or queue reduces heat by 1, failure draws a lookout. Overwatch and Clamber are core procedures that may not need abilities, since the skill check itself is the move.

## Check model proposal

Skill Settings gives the numbers: max skill level 25, XP rewards small 40, medium 60, large 100, huge 150, new skill 200 character XP, training cooldown 10, skill bonus modifier 1, character XP per skill level 5, base upgrade XP 125, starting XP to level 100 plus 40 per level, base learn chance 0.1 plus 0.01 modifier, difficulty bonus 0 across none, magic, combat, and utility.

Bespoke reading, consistent with adopted defaults:

- A check rolls or compares attribute plus skill level against a difficulty set by the Director. Skill level is the training edge, attribute is raw capacity, low attribute traits supply complications on failure.
- Success levels map to XP reward size. A routine success is small, a scene turning success is large, a campaign turning success is huge. XP follows consequence, not repetition, so grinding easy checks pays nothing.
- Learning a new skill is a downtime event: teacher, manual, faction training, or survived exposure, with the 10 percent base chance modified by those supports. Failure still teaches something, a suspected fact or a contact, so downtime is never wasted.
- Training cooldown 10 reads as ten scenes or one downtime period between level ups, preventing a single rest scene from buying mastery.
- SkillType stays coarse, combat and utility in practice, magic unused in examples. Domain tags carry the flavor and should drive which factions teach the skill and which locations reward it.

## Validator additions proposed

- Every skill names exactly one attribute, ID resolves, machine key and ID agree.
- SkillType is one of the settings values, and domain tag is present.
- StartingItems either grants real item IDs or the field is retired from the schema. Empty everywhere is drift.
- Use When differs per skill before promotion beyond ready examples. Boilerplate detection is a warning.
- Ability requirements referencing a skill must resolve, and crossed attribute requirements state intent in design notes.
