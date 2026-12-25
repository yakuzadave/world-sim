---
id: vantarum.proposal.system_gap_fill_05
type: proposal
name: Vantarum System Gap Fill Proposal
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/proposal
  - vantarum/system
---

# Vantarum System Gap Fill Proposal

Draft proposals from Muse on 2026-12-25, at Dave's word that we can improve and fill in the gaps since we are rebuilding this for our own purposes. Approved by Dave the same day. The short binding version lives in adopted-system-defaults-07.md. Each proposal keeps Voyage round trip values intact where they exist and adds a bespoke runtime interpretation beside them, so export fidelity and clean play stop fighting each other.

Design principle for every gap below: the vault stores authored truth, campaign state stores what happened, Python owns arithmetic and legality, agents own framing and voice.

## 1. Hidden information at fact level

Problem: a note level known flag cannot express a known NPC with an unknown secret, and the runtime canvas already splits visible facts from hidden facts allowed for GM agents.

Proposal: hiddenInfo becomes a list of fact objects in frontmatter.

```yaml
hiddenInfo:
  - id: fact.example.secret_debt
    fact: The ferryman owes the clinic for his brother.
    audience: gm
    revealWhen:
      - event: debt_called_in
      - check: intellect
        difficulty: hard
    revealText: The ferryman goes quiet at the clinic stamp.
```

Rules:

- The note level known flag controls whether the object itself can be named to the player.
- Each hidden fact has a stable ID, one plain sentence of truth, an audience, and reveal conditions.
- Campaign state stores discovered fact IDs. The vault note never mutates during play.
- The context packet gives GM agents hidden facts with IDs. The Renderer receives only visible facts and revealText for facts discovered this turn.
- The validator rejects any event that reveals a fact ID that does not exist, and any player facing note that contains a hidden fact sentence verbatim.
- A middle state is allowed in campaign state: suspected. The player has a lead, the fact is not confirmed, and NPCs can lie about it.

This gives discovery a mechanical handle: investigation, blackmail, and confession become events that flip fact IDs, which the Faction agent can react to.

## 2. Event schema, the bespoke core

Problem: agents propose and Python validates, but the event shape and rejection rules are not defined yet.

Proposal: one event object per committed change, stored as an event note and folded into Campaign State.

```yaml
id: event.2026_12_25.001
type: resource_change
turn: 14
scene: scene.toll_gate_17_black
actorId: player.character
targetIds:
  - npc.enclosure_officer
cause: Bribed the officer with a clinic favor chit.
proposedBy: mechanics
deltas:
  resources:
    morale: -1
  clocks:
    heat: 1
  factionStanding:
    faction.enclosure: 1
factsDiscovered: []
itemsGained: []
itemsLost:
  - item.clinic_favor_chit
narrationConstraints:
  - Witnesses saw the exchange.
  - The courier is still holding the sealed package.
validation:
  status: committed
  checks:
    - ids_exist
    - delta_bounds
    - slot_capacity
    - hidden_fact_leak
```

Event types to start: resource_change, clock_change, item_transfer, faction_standing, debt_created, debt_paid, fact_discovered, location_move, quest_state, trigger_fired, death_return, rest.

Validator checks, deterministic and in Python:

- Every ID exists in the runtime bundle.
- Resource and clock deltas stay inside authored bounds, normally 1 to 3 points, larger only from named triggers or abilities.
- Item gains respect slot capacity from Item Settings.
- Ability use respects cooldown state.
- Facts discovered exist and were not already known.
- No hidden fact text reaches player facing fields.
- Quest events reference a quest that passes the quest recipe check in section 7.

Rejected events return a reason code, not prose. The proposing agent gets one repair attempt with the reason attached. A second rejection drops the change and the Director reframes without it. That keeps a bad proposal from stalling a session.

## 3. Resource derivation and damage scale

Problem: paired attributes feed four resources with no formula, and NPC health 66 plus 12 per level sits on a different scale.

Proposal: keep Voyage numbers for export, derive bespoke tracks with one formula everywhere.

Resource maximum equals 4 plus the average of its two attributes, rounded down.

- Both attributes at the starting value 3 gives a track of 7.
- Both at the starting cap 5 gives 9.
- Both at 1 gives 5.
- A mixed pair, 5 and 2, gives 7.

Pairs stay as authored: toughness and wounds for the wounds resource, movement and strength for stamina, cool and leadership for morale, willpower and intellect for focus.

Spending and harm use one severity ladder across all four tracks: 1 is a cost, 2 is a hard hit, 3 is severe, 4 or more needs a named trigger, ability, or death return.

NPC conversion: bespoke wounds equal NPC health divided by 12, rounded up. Minimum health 66 becomes 6 wounds. Each NPC level adds 12 health, which is exactly 1 bespoke wound. The authored numbers already line up, so no retuning is needed, only a stated conversion.

Armor and cover reduce severity by 1 step, never below 0, and a reduction to 0 still leaves a fictional mark such as noise, witnesses, or heat. That keeps the tips honest: most fights have another route, and even a clean win costs something.

Recovery: a rest scene restores stamina and focus fully, morale by 2 if the scene includes allies or a spent victory, and wounds by 1 with care or supplies. Clinic care restores more and creates debt. That ties recovery straight into the death and debt economy.

## 4. Heat and toxicity as pressure clocks

Problem: heat and toxicity live with the resources but behave like clocks, with no stated advance, relief, or payoff.

Proposal: both are six segment clocks owned by the referee, not spendable by the player. Skills and traits modify how they move.

Heat, official attention:

- Advances on public violence, witnessed crime, named exposure, Rumor Spread, and ignoring a warrant or toll.
- Relieved by lying low for a scene, paying a fine or favor, Heat Dump, or giving a faction a better target.
- At 2, a complication: a witness talks, a checkpoint remembers a face.
- At 4, a faction move: patrols, a summons, a price on information.
- At 6, Heat Spike fires: raid, arrest attempt, or public consequence, then heat resets to 3. The city does not forget, it just stops kicking the door today.

Toxicity, exposure:

- Advances on bad air, chemical contact, poison, Toxic Spill, and Augment Glitch implant leaks.
- Relieved by filter canisters, clean air rest, Toxin Flush, and clinic treatment at a price.
- At 2, symptoms: cough, shakes, a stamina cost on exertion.
- At 4, impairment: focus and morale costs, visible sickness that changes how NPCs react.
- At 6, crisis: collapse, organ damage, or an emergency clinic debt, then toxicity resets to 3 with a lasting mark.

Heat Magnet adds 1 extra heat whenever heat advances in public. Bone Dust Ties reduces toxicity gain in the Sintered Barrens and raises it nowhere else, so affiliation is local knowledge, not blanket immunity. That respects the held draft warning on Mind Bulwark: no blanket immunity mechanics.

Visibility: the player sees both clocks. Hidden clocks breed gotcha deaths. Visible clocks breed decisions, which is the game.

## 5. Damage type taxonomy

Problem: fifteen damage types with overlaps and no stated separations.

Proposal: four families, resistance by family, vulnerability by specific type.

- Physical: ballistic, blade, blunt. Armor and cover apply.
- Energy and force: fire, thermal, shock, sonic, pressure. Fire is immediate flame, thermal is sustained heat and environment. Shock is electrical and stuns, sonic hits hearing and morale, pressure crushes and suffocates.
- Chemical and biological: toxin, chemical, corrosion, radiation. Toxin is a dose in a body, chemical is industrial exposure in a place, corrosion eats gear and seals, radiation stays a label with long term marks until the heat and toxicity loop is proven.
- Exotic: psychic, void. Psychic hits focus and morale first, wounds last. Void is rare, authored, and never random.
- Explosive is a delivery method, not a family. An explosive event names its payload family, usually physical plus pressure plus fire.

Validator rule: every damage event names one primary type. Secondary types are fictional marks, not extra severity. That stops damage stacking from becoming arithmetic soup.

## 6. Location graph

Problem: region size 120, radii 2 and 6, travel distance 12 average and 2 minimum, with no units or graph model.

Proposal: locations are nodes, routes are edges, and travel distance is measured in pressure, not meters.

```yaml
routes:
  - toId: location.broke_saint_cantina
    to: "[[The Broke Saint Cantina]]"
    distance: 2
    routeType: market_street
    ownerId: faction.redmarket_gangs
    toll: favor_or_scrip
    hazards:
      - witnesses
    known: true
```

- Distance 2 is a local move inside a district. Distance 12 is a cross district journey that can advance a clock or trigger an encounter.
- Simple radius 2 means a generated location attaches within two hops of a known anchor. Complex radius 6 is the deepest a generated branch can run before it must reconnect to a known place, so the map never becomes a one way tunnel.
- Region size 120 and ten locations per region become a generation budget: a region is fully authored or generated at ten anchor locations, five factions with conflicting claims, and routes that name an owner, a toll, and a hazard.
- Encounters on travel draw from the route owner and hazards first, random tables second. Ask who owns the lift stays true in the data.

## 7. Quest recipe as a validator check

Problem: the five ingredient quest recipe is guidance, not yet a gate.

Proposal: quest objects carry the five ingredients as fields, and the validator scores them.

```yaml
quest:
  clientId: npc.auditor_sella_vane
  pressure: Seven hours of air were shut off on purpose.
  locationId: location.ledger_hall_of_breath
  obstacle: Records are sealed and the notary is armed.
  interests:
    - faction.ledger_hall
    - faction.enclosure
  noncombatRoutes:
    - forgery
    - blackmail
  consequence: Reputation with the Ledger Hall and access to air records.
```

A generated quest missing an ingredient is rejected with a reason code and repaired once, same as events. Authored quests can override with a stated reason in frontmatter, so deliberate exceptions stay deliberate, matching the wounds exception pattern.

Story starts get the same treatment: place, pressure, visible NPC, witnesses, noncombat route as required fields. The eleven existing starts already follow the pattern, so this is codifying practice, not inventing it.

## 8. Tips, name filter, and small systems

Tips: keep display disabled in the Voyage export. In the bespoke runtime, treat tips as narrator guidance always, and optionally surface one player tip every five turns between turns 1 and 50, drawn from tips relevant to the current pressure. A heat tip after a public fight teaches more than a random tip on a timer.

Name filter: extend the structure, not just the list. Add surname parts, guild and faction name parts, and place name parts, each with replacements for generic defaults. Keep the filter a steering guardrail with a validator warning when a generated NPC name matches a filtered generic name.

Skills: keep Voyage values for export. In the bespoke runtime, skill level adds to checks, training cooldown is measured in scenes, and the 10 percent base chance to learn becomes a downtime roll modified by a teacher, a manual, or a faction. Difficulty bonus zero across types stays until play evidence says otherwise. Magic, if it exists in Vantarum, should probably arrive as psychic or machine mediated effects first, given the damage taxonomy.

Ability values: cooldown 25 and bonus 10 read as Voyage scale numbers. Bespoke interpretation: an ability can fire once per scene by default, twice with a resource cost, and its bonus is one severity step or one clock segment. Export keeps the original values.

## 9. Validation additions

Add to the existing policy, same style: errors for legality, warnings for taste.

Errors:

- Relationship link and ID pair disagree, meaning the wiki link names a different object than the ID field.
- Hidden fact ID duplicated, or a reveal condition references a missing event type or fact.
- Draft object marked for Voyage export. New mechanics stay bespoke only until reviewed, per the authoring canvas.
- Quest or story start missing a required ingredient without a stated override.
- Route edge points to a missing location, or a location has no route back to a known anchor within complex radius.

Warnings:

- Generated name matches the name filter.
- Damage type used that is still a label only, such as radiation.
- Clock trigger with no relief route authored. Pressure with no release valve is a design smell.
- Faction with no conflicting interest in its region. Five factions per region should collide, not coexist politely.

## 10. Folder map correction and open slots

Correction to earlier intake: folder 08 is 08_Templates, named in the Import Voyage JSON note. The running index has been fixed.

Still unnamed: 04 and 07. Likely occupants are NPCs or characters, and quests or jobs, based on the object types seen so far. Proposal: confirm from the next sections rather than guessing, and let the folder map in the index stay honest about what is inferred.

## 11. Playtest slice to prove the rebuild

One session, existing material only: Toll Trouble at Toll Gate 17-Black.

- Context packet built from Redmarket, the Enclosure officer, the courier, and gang lookouts, with one hidden fact about the sealed package.
- Quest generated against the five ingredient recipe and scored by the validator.
- Heat clock live and visible, toxicity dormant unless the package leaks.
- Every committed change as an event object, one deliberate bad proposal rejected and repaired to prove the loop.
- Rest scene at the Broke Saint Cantina to test recovery and morale.
- Success criteria: no hidden fact reached player text, every state change has an event, heat moved for a stated reason, and the session summary names discovered facts, debts, and next pressures.

If that slice runs clean, the System rebuild is real and the next sections can pour content into a proven frame.

## Decisions for Dave

Defaults above are ready to approve as a set. The ones most worth a personal call:

1. Visible heat and toxicity clocks, or hidden until they bite?
2. Resource track of 7 at starting attributes, severity ladder 1 to 3, or a larger track?
3. NPC wounds conversion at health divided by 12, giving 6 wounds minimum?
4. Event repair once, then drop, or keep repairing until valid?
5. Tips as narrator guidance plus optional player surfacing, or narrator only?
