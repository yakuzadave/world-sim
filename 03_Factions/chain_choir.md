---
baseLocation: '[[Chain Choir House]]'
baseLocationId: location.chain_choir_house
conflictIds:
- faction.municipal_enclosure
- faction.helix_furnace_combine
conflicts:
- '[[Municipal Enclosure]]'
- '[[Helix Furnace Combine]]'
escalation: Heat 3 verse order corrected, heat 6 choir house watched, heat 10 shift
  song silenced.
export:
  bespoke: true
  voyage: true
factionType: minor
hiddenFacts:
- audience: gm
  id: fact.chain_choir.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Their hymns encode routes through sealed maintenance shafts.
  truth: Their hymns encode routes through sealed maintenance shafts.
hiddenInfo: Their hymns encode routes through sealed maintenance shafts.
id: faction.chain_choir
known: true
leader: '[[Cantor Pask]]'
leaderId: npc.cantor_pask
name: Chain Choir
sells: Rations, chorus signals, sealed shaft routes.
signature: Chain bells, chorus signals, ration pews, calloused hands.
status: ready
tags:
- vantarum/faction
- faction/minor
type: faction
values:
- mutual aid
- work songs
- collective memory
wants: Mutual aid kept, work songs remembered, routes encoded.
---

# Chain Choir

Chain Choir operates from [[Chain Choir House]] and is represented most often by [[Cantor Pask]].

## Public Face

Wants: Mutual aid kept, work songs remembered, routes encoded. Sells: Rations, chorus signals, sealed shaft routes.

## Values

- mutual aid
- work songs
- collective memory

## Methods

Chain bells, ration pews, hymns that carry instructions.

## Hidden Info

> [!secret]
> Their hymns encode routes through sealed maintenance shafts.
