---
aliases:
- faction.null_cartel
baseLocation: '[[The Cold Safe]]'
baseLocationId: location.the_cold_safe
conflictIds:
- faction.guild_of_stamped_mercy
- faction.the_black_switch
conflicts:
- '[[Guild of Stamped Mercy]]'
- '[[The Black Switch]]'
escalation: Heat 3 blank mask tail, heat 6 safe moved, heat 10 name erased from ledgers.
export:
  bespoke: true
  voyage: true
factionType: major
formerName: Null Cartel
hiddenFacts:
- audience: gm
  id: fact.the_unsigned.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: They keep duplicates of records they are paid to erase.
  truth: They keep duplicates of records they are paid to erase.
hiddenInfo: They keep duplicates of records they are paid to erase.
id: faction.the_unsigned
known: true
leader: '[[Kel the Unsigned]]'
leaderId: npc.kel_the_unsigned
name: The Unsigned
sells: Erasure, deniability, duplicate records kept cold.
signature: Blank masks, unsigned receipts, silent brokers.
status: ready
tags:
- vantarum/faction
- faction/major
type: faction
values:
- erasure
- deniability
- controlled absence
wants: Records erased, absence controlled, brokers unnamed.
---

# The Unsigned

The Unsigned operates from [[The Cold Safe]] and is represented most often by [[Kel the Unsigned]].

## Public Face

Wants: Records erased, absence controlled, brokers unnamed. Sells: Erasure, deniability, duplicate records kept cold.

## Values

- erasure
- deniability
- controlled absence

## Methods

Blank masks, unsigned receipts, silence priced by weight.

## Hidden Info

> [!secret]
> They keep duplicates of records they are paid to erase.
