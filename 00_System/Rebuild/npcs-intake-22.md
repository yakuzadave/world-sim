---
id: vantarum.intake.npcs_22
type: intake
name: Vantarum NPCs Intake
status: draft
known: true
source_batch: npc_examples_10
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/npc
---

# Vantarum NPCs Intake

Ten NPC examples received on 2026-12-25, assembled into corpus/04_NPCs. Folder 04 is NPCs, one of the two unnamed folders resolved. Intake analysis, not canon changes beyond rename migration on ingest.

## Inventory

Ready and known, nine:

- Marshal Drem, checkpoint marshal, Municipal Enclosure, Toll Gate 17-Black. Hidden: bribe ledger in evidence locker marked spoiled medicine. Pairs with faction hidden fact, ledger could topple three captains, now it has a hiding place.
- Auditor Rusk, debt auditor, Guild of Stamped Mercy, Red Ledger Countinghouse. Hidden: knows which debts are forged and which forgeries are load-bearing. Countinghouse scene packet now has its named face.
- Kel the Unsigned, record broker, The Unsigned, The Cold Safe. Hidden: blank mask hides a municipal seal tattoo. Arrived as No-Face Kel tied to Null Cartel, renamed on ingest per alias map.
- Marta Helix, Combine contract matriarch, Helix Furnace Combine, Furnace Nine. Hidden: furnace numbers worse than public threats imply.
- Coil Mother Jan, union organizer, Free Coil Union, Union Boltroom. Hidden: one sabotage plan sealed until Helix crosses a line.
- Cantor Pask, labor cantor, Chain Choir, Chain Choir House. Hidden: strike hymn no enforcer recognizes until too late.
- Nessa Gravetide, sump navigator, Gravewater Kin, Gravewater Lock. Hidden: knows which bodies came downstream alive. Sharpens faction fact, bodies before death dates.
- Prior of the Cold Incense, implant prior, Sepulcher of Recovered Hands, Implant Reliquary Vault. Hidden: identifies clients by how implants pray at idle. Arrived as Prior Chrome, renamed on ingest.
- Ilyra Helix-White, succession heir, The Second Voices, Furnace Nine. Hidden: wants Furnace Nine to fail publicly enough to justify a new order. New name, and a second Helix heir beside Marta, which gives the succession thread a living claimant. Role arrived as ascendant heir, renamed to succession heir per ban list. Known true while her faction is known false, flag for Dave: she may be public while the Voices are not, which actually works, heir visible, archive keepers hidden.

Draft and bespoke only, one:

- Grat Husk, quota enforcer, Guild of Stamped Mercy, Furnace Wage Guard. Hidden: off-ledger writ converting heat incidents into wage debt when Municipal Enclosure wants a district quiet. Fullest note in batch: specific At The Table voice, soft voice, immaculate gloves, counting exits, plus Leverage list with fears. Grat is the NPC template, same pattern as Read the Paint and Quota Failure, draft notes carrying the real design.

## Coverage

Leader gaps closed: eight of twelve faction leaders now have notes. Still missing Regent Sol for White Tile Houses, Sable Venn for The Black Switch, Toma Bone-Dust for Bone Dust Reclaimers, Anselm Twice-Heard for The Second Voices, the last being Muse drafted and easy to fill.

New gap: Furnace Wage Guard as location, referenced by Grat, previously named as a power in Quota Failure. It reads as both place and outfit, needs a call: location note, faction note, or both.

Audit: corpus 102 objects, zero errors, 75 references resolved, 10 gap targets, six base locations and four leader NPCs. Rename ingest caught a tooling bug, apply_renames was rewriting alias lines on rerun, fixed and verified idempotent with zero files changed on second run.

## Schema as authored

Fields: id, type, name, status, known, role, faction wiki link plus factionId, location wiki link plus locationId, hiddenInfo string, export flags, tags. Body: role line, At The Table, Hidden Info callout. Grat adds Leverage.

At The Table is identical boilerplate on nine: concrete demand, visible tell, one thing they cannot afford to lose. That sentence is a good instruction and a bad note. Proposal: bespoke layer replaces it per NPC with demand, tell, and cannot-lose as three named fields, Grat Leverage as model. NPC agent in runtime design needs exactly those three to speak with.

Missing runtime fields proposed: wants, leverage list, voice tell, escalation move, what they sell or grant, standing hooks. Health and attributes absent entirely, adopted NPC wounds formula has nothing to attach to until NPC level or health field exists. Proposal: level field, wounds derived, no full attribute block for named NPCs unless they become recurring opponents.

## Hidden fact chains strengthened

- Bribery: Municipal Enclosure ledger, Drem hiding place, Kel municipal seal tattoo. Three notes, one scandal.
- Forged debts: Guild foundational forgeries, Rusk knows which are load-bearing, Grat off-ledger writ. Debt system has faces at every level.
- Furnace failure: Combine falsified reports, Marta numbers worse, Jan sealed sabotage, Ilyra wants public failure, Grat converts incidents to wage debt. Five actors, one furnace, quest recipe satisfied several times over.
- Bodies: Gravewater Kin death dates, Nessa downstream alive. Sump chain gains a witness.
