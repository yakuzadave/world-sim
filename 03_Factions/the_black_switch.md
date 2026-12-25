---
aliases:
- faction.velvet_circuit
baseLocation: '[[Black Switch Yard]]'
baseLocationId: location.black_switch_yard
conflictIds:
- faction.white_tile_houses
- faction.the_unsigned
conflicts:
- '[[The White Tile Houses]]'
- '[[The Unsigned]]'
escalation: Heat 3 soft glove token revoked, heat 6 service crawl closed, heat 10
  switch yard dark.
export:
  bespoke: true
  voyage: true
factionType: minor
formerName: Velvet Circuit
hiddenFacts:
- audience: gm
  id: fact.the_black_switch.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: They maintain a private lift route no regent can audit.
  truth: They maintain a private lift route no regent can audit.
hiddenInfo: They maintain a private lift route no regent can audit.
id: faction.the_black_switch
known: true
leader: '[[Sable Venn]]'
leaderId: npc.sable_venn
name: The Black Switch
sells: Private lifts, introductions, unaudited routes.
signature: Soft gloves, black switch keys, cloth-wrapped cables.
status: ready
tags:
- vantarum/faction
- faction/minor
type: faction
values:
- access
- secrets
- social routing
wants: Access routed, secrets kept, social doors opened quietly.
---

# The Black Switch

The Black Switch operates from [[Black Switch Yard]] and is represented most often by [[Sable Venn]].

## Public Face

Wants: Access routed, secrets kept, social doors opened quietly. Sells: Private lifts, introductions, unaudited routes.

## Values

- access
- secrets
- social routing

## Methods

Soft gloves, black switch keys, cloth wrapped cables.

## Hidden Info

> [!secret]
> They maintain a private lift route no regent can audit.
