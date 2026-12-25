---
baseLocation: '[[Gravewater Lock]]'
baseLocationId: location.gravewater_lock
conflictIds:
- faction.municipal_enclosure
- faction.sepulcher_of_recovered_hands
conflicts:
- '[[Municipal Enclosure]]'
- '[[Sepulcher of Recovered Hands]]'
escalation: Heat 3 lock toll raised, heat 6 ferry refused, heat 10 dead kin names
  struck.
export:
  bespoke: true
  voyage: true
factionType: minor
hiddenFacts:
- audience: gm
  id: fact.gravewater_kin.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: They know which bodies were delivered to the sump before their official
    death dates.
  truth: They know which bodies were delivered to the sump before their official death
    dates.
hiddenInfo: They know which bodies were delivered to the sump before their official
  death dates.
id: faction.gravewater_kin
known: true
leader: '[[Nessa Gravetide]]'
leaderId: npc.nessa_gravetide
name: Gravewater Kin
sells: Sump passage, body recovery, lock knowledge.
signature: Fog lamps, bone charms, black boats, hook poles.
status: ready
tags:
- vantarum/faction
- faction/minor
type: faction
values:
- kinship
- sump routes
- the useful dead
wants: Kin fed, sump routes held, useful dead honored.
---

# Gravewater Kin

Gravewater Kin operates from [[Gravewater Lock]] and is represented most often by [[Nessa Gravetide]].

## Public Face

Wants: Kin fed, sump routes held, useful dead honored. Sells: Sump passage, body recovery, lock knowledge.

## Values

- kinship
- sump routes
- the useful dead

## Methods

Fog lamps, bone charms, black boats, hook poles.

## Hidden Info

> [!secret]
> They know which bodies were delivered to the sump before their official death dates.
