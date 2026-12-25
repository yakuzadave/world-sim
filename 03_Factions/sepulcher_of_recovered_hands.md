---
aliases:
- faction.chrome_sepulcher
baseLocation: '[[Implant Reliquary Vault]]'
baseLocationId: location.implant_reliquary_vault
conflictIds:
- faction.white_tile_houses
- faction.gravewater_kin
conflicts:
- '[[The White Tile Houses]]'
- '[[Gravewater Kin]]'
escalation: Heat 3 confession implant flagged, heat 6 reliquary sealed, heat 10 hands
  reclaimed.
export:
  bespoke: true
  voyage: true
factionType: minor
formerName: Chrome Sepulcher
hiddenFacts:
- audience: gm
  id: fact.sepulcher_of_recovered_hands.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: They archive client confessions inside recovered implants.
  truth: They archive client confessions inside recovered implants.
hiddenInfo: They archive client confessions inside recovered implants.
id: faction.sepulcher_of_recovered_hands
known: true
leader: '[[Prior of the Cold Incense]]'
leaderId: npc.prior_of_the_cold_incense
name: Sepulcher of Recovered Hands
sells: Augment repair, clinic credit, recovered hands.
signature: Polished steel reliquaries, cold incense, surgical hymns.
status: ready
tags:
- vantarum/faction
- faction/minor
type: faction
values:
- augmentation
- devotion
- profitable repair
wants: Implants recovered, devotion profitable, confessions archived.
---

# Sepulcher of Recovered Hands

Sepulcher of Recovered Hands operates from [[Implant Reliquary Vault]] and is represented most often by [[Prior of the Cold Incense]].

## Public Face

Wants: Implants recovered, devotion profitable, confessions archived. Sells: Augment repair, clinic credit, recovered hands.

## Values

- augmentation
- devotion
- profitable repair

## Methods

Polished steel reliquaries, cold incense, surgical hymns.

## Hidden Info

> [!secret]
> They archive client confessions inside recovered implants.
