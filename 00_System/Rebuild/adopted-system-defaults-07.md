---
id: vantarum.design.adopted_system_defaults
type: design
name: Vantarum Adopted System Defaults
status: ready
known: true
approved: 2026-12-25
source_proposal: vantarum.proposal.system_gap_fill_05
tags:
  - vantarum/design
  - vantarum/system
---

# Vantarum Adopted System Defaults

Approved by Dave on 2026-12-25. These defaults govern our rebuild work from here on. They sit beside the authored System notes, they do not rewrite them. Voyage export values stay intact for round trip fidelity, bespoke runtime interpretations below govern play.

Full reasoning and schemas live in system-gap-fill-proposal-05.md. This file is the short binding version.

## Decisions

1. Hidden information is fact level. Each hiddenInfo fact has a stable ID, one sentence of truth, an audience, reveal conditions, and reveal text. Campaign state stores discovered and suspected fact IDs. The Renderer sees visible facts only.
2. Events are the unit of committed change, with typed deltas, narration constraints, and validator reason codes. A rejected proposal gets one repair attempt, then drops and the Director reframes.
3. Resource maximum equals 4 plus the average of its contributing attributes, rounded down. Contributors: stamina from movement, weapon_skill, strength, and attacks; focus from ballistic_skill, initiative, willpower, and intellect; wounds from toughness and wounds; morale from cool and leadership. Starting attributes give a track of 7, and character resources gain 1 maximum per level. The authored base value 4 is the first term of the formula. Severity ladder: 1 cost, 2 hard hit, 3 severe, 4 or more only from named triggers, abilities, or death return. Formula amended and approved by Dave on 2026-12-25 after attribute examples showed contributors are four, four, two, and two rather than pairs.
4. NPC bespoke wounds equal NPC health divided by 12, rounded up. Minimum health 66 becomes 6 wounds, each level adds 1 wound.
5. Armor and cover reduce severity by 1 step, never below 0, and a full reduction still leaves a fictional mark.
6. Authored recovery rates govern. Downtime restores recharge rate 1 for stamina, morale, and focus. A rest scene multiplies it: stamina restores 3, morale and focus restore 2. Wounds restore 0 without treatment. Treatment through Black Clinic Hands, clinic care at a debt price, or supplies spent in a rest scene is the wounds recovery route. Heat and toxicity restore 0 without relief actions.
7. Heat and toxicity are visible ten segment pressure clocks, referee owned, not player spendable, starting at 0 with no passive recharge. Thresholds at 3 complication, 6 faction or impairment move, 10 crisis trigger fires and the clock resets to 6. Rescaled from six segments and approved by Dave on 2026-12-25 after resource examples showed authored max value 10.
8. Damage resolves by family: physical, energy and force, chemical and biological, exotic. Explosive is a delivery method naming a payload family. One primary type per damage event, secondary types are fictional marks.
9. Locations form a route graph. Distance is pressure: 2 local, 12 cross district. Routes name an owner, a toll, and hazards. Generated branches reconnect to a known anchor within complex radius 6.
10. The quest recipe and story start construction are validator gates with required fields. Authored exceptions carry a stated override reason.
11. Tips are narrator guidance always, with optional player surfacing every five turns drawn from the current pressure. Voyage export keeps display disabled.
12. Name filter extends in structure to surname, faction, and place name parts, with a validator warning on filtered generic names.
13. Skills and abilities keep Voyage values for export. Bespoke runtime: skill level adds to checks, training cooldown in scenes, ability once per scene by default and twice with a resource cost, bonus worth one severity step or one clock segment.
14. Validation additions adopted: link and ID pair agreement, hidden fact ID uniqueness, draft objects barred from Voyage export, quest and story start ingredient gates, and route graph integrity as errors. Name filter hits, label only damage types, clocks with no relief route, and factions with no conflicting interest as warnings.
15. Canvas files are read and written with PyJSONCanvas.

## Still open

- Folders 04 and 07, to be confirmed by incoming sections rather than guessed.
- AGENTS.md, the vault steward prompt, Dataview dashboards, and sidecar internals, awaiting batches.
- Playtest evidence from the Toll Trouble slice, which can retune numbers above without reopening the structure.

## Next proof

Run the Toll Trouble playtest slice from the proposal once Rules and World material lands: context packet with one hidden fact, validator scored quest, visible heat clock, event log with one rejected and repaired proposal, rest scene recovery, and a session summary naming discovered facts, debts, and next pressures.
