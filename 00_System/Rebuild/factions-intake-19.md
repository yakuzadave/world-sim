---
id: vantarum.intake.factions_19
type: intake
name: Vantarum Factions Intake
status: draft
known: true
source_batch: faction_examples_10
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/faction
---

# Vantarum Factions Intake

Ten faction examples received on 2026-12-25, assembled into corpus/03_Factions. Intake and conflict graph analysis, not canon changes.

## Inventory

Major factions, ready and known, Voyage export true:

- Ledger Guild, faction.ledger_guild, base Red Ledger Countinghouse, leader Auditor Rusk. Values debt, record keeping, enforceable truth. Conflicts Null Cartel, Free Coil Union. Hidden: some foundational debts are forged, city depends on belief.
- Null Cartel, faction.null_cartel, base Null Exchange, leader No-Face Kel. Values erasure, deniability, controlled absence. Conflicts Ledger Guild, Velvet Circuit. Hidden: duplicates of erased records kept.
- Helix Furnace Combine, faction.helix_furnace_combine, base Furnace Nine, leader Marta Helix. Values furnace output, worker discipline, industrial control. Conflicts Free Coil Union, Helix Ascendants. Hidden: production ledgers failing faster than public records admit.
- Free Coil Union, faction.free_coil_union, base Union Boltroom, leader Coil Mother Jan. Values worker survival, repair truth, shared leverage. Conflicts Helix Furnace Combine, Ledger Guild. Hidden: proof Helix falsified pressure data before three worker deaths.
- Spire Regents, faction.spire_regents, base Regent Lift Terminus, leader Regent Sol. Values altitude, lineage, clean air. Conflicts Velvet Circuit, Free Coil Union. Hidden: regent houses functionally bankrupt behind ceremonial access rights.

Minor factions, ready and known:

- Chrome Sepulcher, faction.chrome_sepulcher, base Sepulcher Vault, leader Prior Chrome. Values augmentation, devotion, profitable repair. Conflicts Spire Regents, Gravewater Kin. Hidden: confessions archived inside recovered implants.
- Velvet Circuit, faction.velvet_circuit, base Velvet Switchyard, leader Sable Venn. Values access, secrets, social routing. Conflicts Spire Regents, Null Cartel. Hidden: private lift route no regent can audit.
- Gravewater Kin, faction.gravewater_kin, base Gravewater Lock, leader Nessa Gravetide. Values kinship, sump routes, the useful dead. Conflicts Municipal Enclosure, Chrome Sepulcher. Hidden: bodies delivered before official death dates.
- Chain Choir, faction.chain_choir, base Chain Choir House, leader Cantor Pask. Values mutual aid, work songs, collective memory. Conflicts Municipal Enclosure, Helix Furnace Combine. Hidden: hymns encode routes through sealed maintenance shafts. New name, not referenced by earlier material, and the only faction built on mutual aid rather than leverage.

Minor, draft, known false, bespoke only:

- Bone Dust Reclaimers, faction.bone_dust_reclaimers, base Ash Sieve Yard, leader Toma Bone-Dust. Values salvage, ash rights, proof by residue. Conflict Helix Furnace Combine only. Hidden: best salvage is documentary evidence, not metal. Draft status sits oddly against Sintered Barrens and Bone Filter Fields ready, worth a promotion review.

## Coverage against the gap register

Nine of eleven referenced factions arrived. Still missing: Municipal Enclosure, referenced five times including two faction conflict lists, and Helix Ascendants, referenced four times. Chain Choir arrived unreferenced, a twelfth faction the graph did not know about, which is good news for the Furnace Belt social layer.

New gaps opened by this batch: ten leader NPCs, No-Face Kel, Cantor Pask, Nessa Gravetide, Marta Helix, Auditor Rusk, Prior Chrome, Regent Sol, Toma Bone-Dust, Coil Mother Jan, Sable Venn. Four base locations: Chain Choir House, Gravewater Lock, Ash Sieve Yard, Velvet Switchyard. Audit: corpus 90 objects, zero errors, 47 references resolved, 16 gap targets.

## Schema as authored

Fields: id, type, name, status, known, factionType major or minor, baseLocation wiki link plus baseLocationId, leader wiki link plus leaderId, values list of three, conflicts wiki list plus conflictIds parallel list, signature, hiddenInfo string, export flags, tags. Body: operates from and represented by line, Public Face, Values, Methods, Hidden Info callout.

Signature is visualTags for factions: blank masks and unsigned receipts, chain bells and ration pews, fog lamps and bone charms. Renderer guidance again, mandatory in spirit.

Public Face and Methods are identical boilerplate on all ten, same drift as skills, regions, locations. Values and signature carry the real identity. Methods especially needs per faction text, because faction agents will act from it: pressure, contracts, public examples cannot be every faction's method or every faction plays the same.

Missing fields the runtime will want: wants, leverage, what they sell, escalation moves, clock or standing track. Values imply wants, conflicts imply escalation targets, base location implies territory. Proposal: bespoke layer adds wants, sells, escalation list of three moves tied to heat thresholds, and standing as campaign state, not note state.

## Conflict graph

Nineteen conflict edges declared. Reciprocal pairs: Ledger and Null, Ledger and Free Coil, Free Coil and Helix Combine, Null and Velvet, Regents and Velvet, Chrome and Gravewater. One way edges: Bone Dust toward Helix Combine, Chain Choir toward Helix Combine, Chrome Sepulcher toward Spire Regents, Spire Regents toward Free Coil Union. Missing targets: Municipal Enclosure twice, Helix Ascendants once.

One way edges read as design, not error. Bone Dust and Chain Choir both resent the Combine, which does not bother listing them back. Chrome Sepulcher wants regent standing the Regents do not contest directly. Regents list Free Coil as a threat from below, Free Coil aims at Combine and Ledger instead. Asymmetry is information. Validator should report one way edges, never auto fix them.

Quest recipe check: every region now has at least two factions with declared conflicts among the received set except where Municipal Enclosure or Helix Ascendants carry the second interest. Redmarket Ledger against Null works today. Furnace Belt Combine against Free Coil works today. Spireline Regents against Velvet works today. Countinghouse debt scene packet from world wiring is now fully authored except Auditor Rusk as NPC.

## Validator additions proposed

- Base location and leader IDs resolve or report as section gaps.
- Values exactly three, signature present.
- Conflicts parallel arrays equal length, order matched, one way edges reported as information.
- Major factions base at ready known locations, minor may base at unknown.
- Methods and Public Face differ per faction, boilerplate warning.
- Draft faction referenced by ready objects gets promotion review flag, Bone Dust being the live case.
