---
aliases:
- faction.ledger_guild
baseLocation: '[[Red Ledger Countinghouse]]'
baseLocationId: location.red_ledger_countinghouse
conflictIds:
- faction.the_unsigned
- faction.free_coil_union
conflicts:
- '[[The Unsigned]]'
- '[[Free Coil Union]]'
escalation: Heat 3 receipt shrine watch, heat 6 debt called publicly, heat 10 stamp
  withheld citywide.
export:
  bespoke: true
  voyage: true
factionType: major
formerName: Ledger Guild
hiddenFacts:
- audience: gm
  id: fact.guild_of_stamped_mercy.hidden
  revealConditions:
  - discovered in play
  - chain partner discovered
  revealText: Some foundational debts are forged, but the city depends on them being
    believed.
  truth: Some foundational debts are forged, but the city depends on them being believed.
hiddenInfo: Some foundational debts are forged, but the city depends on them being
  believed.
id: faction.guild_of_stamped_mercy
known: true
leader: '[[Auditor Rusk]]'
leaderId: npc.auditor_rusk
name: Guild of Stamped Mercy
sells: Legal mercy, debt restructuring, enforceable truth.
signature: Red ledgers, chain abaci, armed clerks, stamped mercy.
status: ready
tags:
- vantarum/faction
- faction/major
type: faction
values:
- debt
- record keeping
- enforceable truth
wants: Debts believed, ledgers obeyed, mercy stamped at price.
---

# Guild of Stamped Mercy

Guild of Stamped Mercy operates from [[Red Ledger Countinghouse]] and is represented most often by [[Auditor Rusk]].

## Public Face

Wants: Debts believed, ledgers obeyed, mercy stamped at price. Sells: Legal mercy, debt restructuring, enforceable truth.

## Values

- debt
- record keeping
- enforceable truth

## Methods

Audit first, stamp second, armed clerks when paper fails.

## Hidden Info

> [!secret]
> Some foundational debts are forged, but the city depends on them being believed.
