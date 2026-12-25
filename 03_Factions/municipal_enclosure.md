---
baseLocation: '[[Toll Gate 17-Black]]'
baseLocationId: location.toll_gate_17_black
conflictIds:
- faction.chain_choir
- faction.gravewater_kin
conflicts:
- '[[Chain Choir]]'
- '[[Gravewater Kin]]'
escalation: Heat 3 description taken, heat 6 warrant pattern, heat 10 enclosure sweep.
export:
  bespoke: true
  voyage: true
factionType: major
hiddenFacts:
- audience: gm
  id: fact.municipal_enclosure.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: A bribery ledger could topple three checkpoint captains if it surfaced
    intact.
  truth: A bribery ledger could topple three checkpoint captains if it surfaced intact.
hiddenInfo: A bribery ledger could topple three checkpoint captains if it surfaced
  intact.
id: faction.municipal_enclosure
known: true
leader: '[[Marshal Drem]]'
leaderId: npc.marshal_drem
name: Municipal Enclosure
sells: Permits, checkpoint passage, official blindness.
signature: Permit seals, shock mauls, bad lamps, numbered gates.
status: ready
tags:
- vantarum/faction
- faction/major
type: faction
values:
- order
- permits
- managed movement
wants: Movement managed, permits obeyed, gates numbered.
---

# Municipal Enclosure

Municipal Enclosure operates from [[Toll Gate 17-Black]] and is represented most often by [[Marshal Drem]].

## Public Face

Wants: Movement managed, permits obeyed, gates numbered. Sells: Permits, checkpoint passage, official blindness.

## Values

- order
- permits
- managed movement

## Methods

Permit seals, shock mauls, bad lamps, bribe ledgers denied.

## Hidden Info

> [!secret]
> A bribery ledger could topple three checkpoint captains if it surfaced intact.
