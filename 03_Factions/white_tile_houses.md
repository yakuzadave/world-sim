---
aliases:
- faction.spire_regents
baseLocation: '[[Altitude Seal Terminus]]'
baseLocationId: location.altitude_seal_terminus
conflictIds:
- faction.the_black_switch
- faction.free_coil_union
- faction.second_voices
- faction.sepulcher_of_recovered_hands
conflicts:
- '[[The Black Switch]]'
- '[[Free Coil Union]]'
- '[[The Second Voices]]'
- '[[Sepulcher of Recovered Hands]]'
escalation: Heat 3 altitude permit review, heat 6 lift access revoked, heat 10 house
  default notice.
export:
  bespoke: true
  voyage: true
factionType: major
formerName: Spire Regents
hiddenFacts:
- audience: gm
  id: fact.white_tile_houses.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Several regent houses are functionally bankrupt but hiding behind ceremonial
    access rights.
  truth: Several regent houses are functionally bankrupt but hiding behind ceremonial
    access rights.
hiddenInfo: Several regent houses are functionally bankrupt but hiding behind ceremonial
  access rights.
id: faction.white_tile_houses
known: true
leader: '[[Regent Sol]]'
leaderId: npc.regent_sol
name: The White Tile Houses
sells: Altitude permits, clean air access, ceremonial legitimacy.
signature: White tiles, altitude seals, quiet guards, perfumed air.
status: ready
tags:
- vantarum/faction
- faction/major
type: faction
values:
- altitude
- lineage
- clean air
wants: Altitude kept, lineage believed, clean air inherited.
---

# The White Tile Houses

The White Tile Houses operates from [[Altitude Seal Terminus]] and is represented most often by [[Regent Sol]].

## Public Face

Wants: Altitude kept, lineage believed, clean air inherited. Sells: Altitude permits, clean air access, ceremonial legitimacy.

## Values

- altitude
- lineage
- clean air

## Methods

White tiles, quiet guards, perfumed air, delay as weapon.

## Hidden Info

> [!secret]
> Several regent houses are functionally bankrupt but hiding behind ceremonial access rights.
