---
id: vantarum.intake.system_02
type: intake
name: Vantarum System Intake 02
status: draft
known: true
source_batch: system_folder_next_10
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/system
---

# Vantarum System Intake 02

Second batch received in the Voyage worldbuilding side chat on 2026-12-25. Ten more System folder notes, bringing the running total to twenty. This file is an intake ledger, not canon.

## Inventory

- Other Settings, system.other_settings: character level XP, max level, NPC health scaling
- Tip Settings, system.tip_settings: fifteen player tips, display currently disabled
- Story Starts, system.story_starts: Random plus ten named opening situations
- Schema Notes, system.schema_notes: baseline object metadata and relationship pattern
- Skill Settings, system.skill_settings: skill levels, XP rewards, learning chance, training
- Story Settings, system.story_settings: world background and quest generation guidance
- Referee Guide, system.referee_guide: pressure first, every deal costs, secrets stay local
- Sidecar Command Reference, system.sidecar_command_reference: seed, index, validate, compile, import, report
- Player Quickstart, system.player_quickstart: four resources and the four step play loop
- Name Filter Settings, system.name_filter_settings: six generic names, six replacements each

All ten match the first batch pattern: status ready, known true, bespoke export true, Voyage export false.

## What this batch settles

### Schema baseline

Every game object gets one Markdown file. Baseline metadata is id, type, name, status, known, export flags, and tags. The example defaults are status draft, known false, and both exports true, which makes the System notes the exception: ready, known true, bespoke only.

Relationships come in pairs. Humans get a wiki link, machines get a stable ID, as in a region link beside a regionId field.

Hidden material has a named home now. The Referee Guide puts it in hiddenInfo frontmatter and GM facing callouts, never in player facing quickstarts.

Still open from batch one: whether discovery is tracked per note, per field, or per fact, and what shape hiddenInfo takes. A single string, a list of facts, and a structured object with discovery conditions would each build a different runtime.

### The world in one page

Vantarum Hive rises from the poisoned world of Kharon VI. Upper spires inherit clean air, mid stack manufactoria burn day and night, and the underworks sprawl through forgotten decks, flooded sump cathedrals, dead transit arteries, illegal shrines, and gang held corridors where law is a rumor with a gun.

Life runs on scrip, favors, water rights, ammunition, and medical credit. The player starts with more need than safety. The story is not saving the galaxy. It is surviving the machine, gaining leverage, choosing loyalties, and deciding who to become when every ladder is greased with someone else's blood.

Archetypes named: ganger, scavenger, failed noble, guild apprentice, rogue medic, ash runner, municipal enforcer, pit fighter, data clerk, tech heretic, prophet, hired gun, underhive nobody with one useful skill.

### Quest recipe

Quests are jobs, favors, disputes, investigations, raids, rescues, bargains, pilgrimages, sabotage runs, recovery missions, political maneuvers, or survival problems. Each one needs five ingredients:

1. A concrete client or pressure
2. A location with a practical obstacle
3. At least two factions or NPCs with conflicting interests
4. A noncombat route, such as negotiation, stealth, repair, forgery, intimidation, blackmail, medicine, performance, or trade
5. A consequence that changes reputation, territory, resources, access, or relationships

Scale rule: avoid epic destiny unless earned through play. Street level first, larger machinery emerges.

This recipe is testable. A validator or a Director agent could score a generated quest against the five ingredients before it reaches the player. That is a strong candidate for our bespoke layer.

### Play loop and resources

Player Quickstart confirms the four resources from batch one: wounds for real harm, stamina for exertion and breath, morale for nerve and social pressure, focus for concentration and mental strain.

Loop: take a job or answer a pressure, navigate faction demands, risk resources to get leverage, decide who pays when the city pushes back.

Referee Guide adds the GM side of the same loop. Play should feel pressured, material, factional, and immediate. If the table stalls, advance a pressure clock, bring a faction agent on screen, or make the air worse. The city sells heat, clean air, movement, legal mercy, medical care, and memory.

### Story starts as a pattern

Eleven starts: Random as the default, plus Toll Trouble, Bad Air Shift, Sump Ferry Debt, The Broke Saint Job, Ashline Run, White Mask Error, Cinderlift Drop, Clinic Bill Comes Due, Moth Canal Quarantine, and The Breath Ledger.

Areas and anchor locations:

- Redmarket: Toll Gate 17-Black, The Broke Saint Cantina, Dross Saint Clinic
- Furnace Nine: The Brass Lung, Cinderlift 9
- Black Sump: Mournlight Ferry, Moth Canal
- Ash Verge: Pale Road Beacon
- The Wireways: White Mask Annex
- Crownsmoke Spire: Ledger Hall of Breath

Named people and powers surfacing here: an Enclosure officer, a Free Coil contact, Brakk Helix-Low, Vexa Morrowglass, Mire-Anka, Auditor Sella Vane, a Cartel skiff, and gang lookouts.

Every named start follows the same construction: a concrete place, immediate pressure that is not yet violent, a visible NPC with an ask or a secret, witnesses, and a route besides fighting. Several also plant a debt, a sealed object, or a name spoken wrong. The Random start states the rule outright: practical pressure, visible NPC, at least one route besides fighting, no predetermined destiny.

That construction is a template we can reuse for generated openings and for expansion content.

### Tips are design principles in disguise

Fifteen tips, display disabled, interval 5 turns, minimum 1, maximum 50.

Read as principles, they say: ownership matters, most fights have another route, look around is safe and informative, NPCs remember mercy and humiliation, public and private consequences differ, bad air and debt and noise and heat and reputation rival bullets, rest scenes matter, and when stuck look for a person, a machine, a route, or a ledger.

Two lines carry the whole setting voice: the upper hive lies with documents while the lower hive tells the truth with paint, and do not trust a clean room in a dirty district.

Open point: with display disabled, are tips narrator guidance, loading screen material, or a retired Voyage feature kept for round trip fidelity?

### Name filter as tone control

Six generic names are replaced, six options each, thirty six replacements in total: Marcus, Elara, Pip, Serra, Malik, and Mira map to harder edged names such as Kade, Voss, Vesper, Sable, Nix, Tarn, Valka, Hest, Tovan, Bram, Noor, and Zara.

This is a small, clever bespoke move. It steers generated NPCs away from generic fantasy defaults without a style lecture in every prompt. Worth extending later with surnames, guild names, and place name parts.

## Numbers captured

### Levels and NPC health

Starting level up requirement 1000 XP, extra required XP per character level 400, max character level 100. NPC health per level 12, NPC minimum health 66.

### Skills

Max skill level 25, max skill success level 25. Skill XP rewards: small 40, medium 60, large 100, huge 150. New skill grants 200 character XP. Training cooldown 10. Skill bonus modifier 1. Character XP per skill level 5. Base XP from skill upgrade 125. Difficulty bonus is 0 for none, magic, combat, and utility. Starting XP to level a skill is 100, with 40 additional XP required per skill level. Base chance to learn a new skill is 0.1, learning bonus modifier 0.01.

## Scale tension worth naming

Batch one gave the player four resource tracks fed by paired attributes. This batch gives NPCs a minimum health of 66 plus 12 per level, combat base XP of 90 from batch one, and level requirements starting at 1000 XP.

Those numbers belong to a Voyage health and XP scale. The four resource tracks belong to our bespoke scale. Both can coexist if NPC health is an export and round trip concern while resources govern play at the table, but the seam needs a decision: which scale does damage actually move, and what converts between them?

The same question applies to skills. A 10 percent base chance to learn, zero difficulty bonus across all skill types including magic, and rewards in the hundreds read like reconstructed Voyage values awaiting our tuning pass.

## Sidecar surface

Commands run from the vault root with the local Python environment active: seed, index, validate with strict and warnings as errors modes, compile-runtime, compile-voyage, import-voyage, and report. Import and export reports land in 09_Exports.

Open point: what seed creates, what index stores, and which validation rules exist today. Those answers decide how much of the event schema work is new building versus extending a working tool.

## Referenced but not in this batch

- Region, location, faction, and NPC notes behind the story starts
- Resource notes for wounds, stamina, morale, and focus
- Skill notes and the skill type registry behind magic, combat, and utility
- The sidecar code and its validation rules
- Pressure clocks, named in the Referee Guide but not defined in either batch

## Updated design questions

1. Hidden information granularity and hiddenInfo shape. Still the sharpest open question.
2. Damage scale. Voyage NPC health, bespoke resource tracks, or a conversion between them?
3. Quest recipe as validator. Should generated quests be scored against the five ingredients before play?
4. Tips with display disabled. Narrator guidance, player material, or round trip residue?
5. Pressure clocks. What advances them, who can see them, and what happens at full?
6. Name filter scope. Extend to surnames, factions, and places, or keep it a small NPC guardrail?
