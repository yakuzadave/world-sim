---
id: vantarum.intake.templates_23
type: intake
name: Vantarum Templates Intake
status: draft
known: true
source_batch: templates_10
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/template
---

# Vantarum Templates Intake

Ten Templater templates received on 2026-12-25, stored verbatim in corpus/08_Templates. More templates coming in another batch per Dave. Intake analysis, not canon changes.

## Inventory

- Location template. Matches authored location schema exactly, radius default 10, complexity complex, detail detailed, areas empty map, visualTags empty list. Body adds Description, Features, History sections authored examples do not carry.
- Faction template. Matches authored faction schema, factionType default minor. Body carries Wants and Relationships sections. Authored faction examples dropped Wants, which is the field runtime faction agents need most. Template is ahead of examples.
- NPC template. Matches authored NPC schema. Body carries Description, Personality, Goals. Authored NPC examples dropped all three and kept boilerplate At The Table. Template ahead of examples again.
- Campaign State template. Type campaign, Voyage export false, bespoke true, correctly runtime only. Body: Overview, Current Focus, Discovered Secrets, Regions, Factions Involved, Clocks as free yaml block. Thin against adopted design, see below.
- Dice Roll template. Type dice_roll, formula 1d20, modifier, purpose, outcome, consequences.
- Combat Roll template. Type combat_roll, weapon, target, damage, attack roll 1d20 plus bonus, damage roll, hit or miss, damage dealt.
- Initiative template. Type initiative, combat link, participant, modifier, formula 1d20, turn order list, round notes.
- Oracle Roll template. Type oracle_roll, question, table link, formula 1d6, result, interpretation prompts, follow-up.
- Encounter Roll template. Type encounter_roll, location link, encounter table link, formula 1d6, threat level, scene setup with engage or avoid consequence.
- Fleet template. Type fleet, faction, commander, strength, readiness, ships, order of battle, doctrine, tactics. Space fleet residue in a hive city setting, see below.

## Findings

Dice model is now evidenced. Checks and combat run 1d20 plus modifier, oracle and encounter tables run 1d6. That settles the core die for skill check proposal: attribute plus skill level plus 1d20 against difficulty, or modifier derived from attribute. Combat damage formula is free text per weapon, severity ladder mapping still needs a bridge: damage roll result to wounds severity 1 to 3.

Roll records are first class objects. Dice, combat, initiative, oracle, encounter rolls each get a note with stable ID, created and updated dates. That fits event sourced campaign state well: a roll note is an event with provenance. Proposal: roll templates unify into one event template with kind field, or stay separate types sharing event schema fields, scene link, actor, result, consequences, clock deltas.

Templates carry created and updated Templater dates. Authored examples do not. Either examples predate templates or dates get stripped on export. Validator should not require dates until that is settled.

ID generation from title, lowercase, spaces and hyphens to underscores. That means renaming a note title silently forks identity unless ID edited by hand. Alias map discipline matters here, and ban list check belongs in template prompts or validator, since title becomes ID.

Field naming drift inside templates: faction_id and encounter_table_id snake case against factionId and locationId camel case elsewhere, roll_formula and threat_level snake case. Schema convention table should settle before more templates arrive.

Export defaults: roll templates Voyage export true while status draft, which violates adopted rule draft objects barred from Voyage export. Campaign template correctly bespoke only. Proposal: templates default voyage false, promotion flips it, matching Bone Dust and Grat pattern.

## Campaign State against adopted design

Template is a starting sketch. Adopted design needs structured fields, not prose lists:

- Clocks: heat and toxicity values 0 to 10, threshold state, last relief action.
- Discovered and suspected fact IDs, not secret prose, so Renderer can filter.
- Faction standing per faction ID, debts owed and held with creditor, amount or favor, due condition.
- Current location and route, scene ID, session count.
- Character resource current values against maximums.
- Armed triggers and cooldowns, recurring trigger last fired scene.
- Event log links, last committed event ID.

Proposal: bespoke campaign state schema drafted from adopted defaults, template updated to match, Dave approves before playtest. This is Tier 1 gap closing work.

## Fleet template

Nothing else in received material mentions ships, fleets, or space travel. Kharon VI is a poisoned world with a vertical hive, story is street level. Fleet reads as seeding residue from a broader Voyage template set. Options: retire it, or reskin as convoy and lift fleet inside the hive, ash convoys to Sintered Barrens, sump boat flotillas for Gravewater Kin, lift car fleets for White Tile Houses. Reskin keeps order of battle structure useful at hive scale. Dave call.

## Validator additions proposed

- Template fields match type schema, drift reported when examples drop template sections like Wants, Personality, Goals.
- Draft status with Voyage export true is error, templates included.
- Title generated ID checked against ban list tokens.
- Roll note result and consequences required before status ready.
- Campaign state clocks within 0 to 10, fact IDs resolve.
