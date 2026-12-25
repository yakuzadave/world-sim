---
id: vantarum.intake.templates_24
type: intake
name: Vantarum Templates Intake Second Batch
status: draft
known: true
source_batch: templates_10_second
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/template
---

# Vantarum Templates Intake, Second Batch

Ten more templates received on 2026-12-25, stored verbatim in corpus/08_Templates, twenty templates total. Intake analysis, not canon changes.

## Inventory

Useful now:

- Skill Check template. Type skill_check, skill, ability, modifier, formula 1d20 plus modifier, success or failure. No difficulty field, see findings.
- Saving Throw template. Type saving_throw, character, ability or defense, difficulty default 10, modifier, formula 1d20, effect on success and failure. Difficulty lives here and not in Skill Check.
- Skill template. Matches authored skill schema, skillType default utility, startingItems empty list. Body carries Failure Complications and Advancement sections authored skills dropped or boilerplated.
- Oracle Table template. Type oracle_table, question, formula 1d6, six result rows, interpretation. Table as authored object, roll as separate record, clean split.
- Session template. Type session, ID from date, campaign link plus campaignId campaign.active_campaign, sessionNumber, discoveredIds list, Voyage export false bespoke true. Body Recap, Active Pressures, Discoveries, GM Notes.

Space residue cluster, six templates:

- Ship Engagement, attacker, defender, range band, hull, shields, morale table, round log.
- Ship Module, module type, manufacturer, power draw, crew required, compatible classes.
- Shipyard, operator, capacity, services, repairs, refit, new construction.
- Species, homeworld, biological traits, technology level, alignment.
- Planet, system, climate, size, gravity, terrain, resources.

With Fleet from first batch, seven of twenty templates are starship and space opera material. Nothing in authored Vantarum material uses ships, species, planets, or shields. Kharon VI is one poisoned world, Vantarum Hive is the setting, story is street level.

## Findings

Check model sharpens. Saving throw difficulty defaults to 10, modifier added to 1d20. Skill check has modifier but no difficulty, outcome success or failure with nowhere to record target. Proposal: skill_check gains difficulty field default 10, actor, skillId and abilityId stable links, consequence and clock delta fields, matching saving throw shape. One check record schema, kind field distinguishing skill check, saving throw, combat roll, dice roll.

Ability field in both check templates is ambiguous. In Vantarum schema ability is a type, Jury Rig and Heat Dump. In saving throw tradition ability means attribute. Template says Ability or Defense. Rename to attribute with attributeId, or the validator will chase ability IDs that are really attributes.

Session template is the strongest runtime template received. DiscoveredIds list is exactly fact level hiddenInfo storage in embryo, IDs not prose. CampaignId campaign.active_campaign gives campaign state a stable target. Session number, date ID, bespoke only export all correct. Proposal: session gains eventIds list, clock values at close, debts changed, faction standing changes, next pressures. Summarizer writes it after validation, per runtime workflow.

Skill template confirms startingItems is authored schema, not residue. Empty on all nine skills is then a content gap: Medicae should grant medicae patches, Chem Resilience filter canisters, or field stays empty by design and items come from archetype kits. Item batch will settle it.

Oracle table six rows fixed. Encounter tables referenced by Encounter Roll template presumably same shape. Proposal: table template generalizes, rows with weight, result text, optional trigger or faction link, so oracle, encounter, rumor, and loot tables share one schema. Dice roller tooling already handles weighted tables locally.

## Space residue decision

Three options for seven space templates:

1. Retire to an archive folder, keep vault clean, Vantarum is hive only.
2. Reskin at hive scale. Ship Engagement becomes convoy ambush and lift shaft fight, hull becomes structure, shields drop. Ship Module becomes vehicle and lift module, power draw fits heat economy. Shipyard becomes dockyard and lift works, Gravewater boats and ash convoys need repair places anyway. Species becomes peoples of the hive, vat grown, sump adapted, spire bred, traits list already there. Planet becomes Kharon VI single entry or retire.
3. Keep as expansion reserve, draft and bespoke only, for off world arcs later.

Recommendation: reskin Shipyard and Species, they fill real gaps, dockyards for sump and ash routes, peoples for character creation. Retire Ship Engagement, Ship Module, Planet, Fleet unless Dave wants vehicle combat. Alignment field in Species should go either way, faction standing replaces it.

## Validator additions proposed

- Check records require difficulty, actor, result, consequence before ready.
- Ability field in check templates resolves to attribute IDs, rename proposed.
- Session discoveredIds resolve to fact or object IDs, sessionNumber unique per campaign.
- Oracle table rows exactly six for 1d6, no empty outcomes at ready.
- Space residue types warn in Vantarum corpus until Dave decides retire or reskin.
