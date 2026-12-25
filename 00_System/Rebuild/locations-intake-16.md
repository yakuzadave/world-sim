---
id: vantarum.intake.locations_16
type: intake
name: Vantarum Locations Intake
status: draft
known: true
source_batch: location_examples_10
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/location
---

# Vantarum Locations Intake

Ten location examples received on 2026-12-25, assembled into corpus/02_World/Locations. Intake and scene proposal, not canon changes.

## Inventory by region

Furnace Belt, both ready and known:

- Furnace Nine, location.furnace_nine, coordinates negative 1, 0. Roaring furnace complex, heat contracts and failing pressure systems. Factions: Helix Furnace Combine, Free Coil Union, Helix Ascendants. Hidden: running hotter than safety logs admit, bleed valves stripped for parts.
- Union Boltroom, location.union_boltroom, coordinates negative 2, 0. Hidden union room in an abandoned bolt store. Factions: Free Coil Union, Helix Furnace Combine. Hidden: working pressure map proves Helix negligence.

Redmarket, both ready and known:

- Null Exchange, location.null_exchange, coordinates 2, negative 2. Market within a market where names, records, access phrases, and memories disappear for a price. Factions: Null Cartel, Ledger Guild. Hidden: duplicate of every erased record in a cold safe behind a fishmonger stall.
- Red Ledger Countinghouse, location.red_ledger_countinghouse, coordinates 1, negative 1. Debt recorded with ritual care, enforced with practical cruelty. Faction: Ledger Guild only. Hidden: oldest ledger pages on ration paper signed by the first municipal wardens.

Spireline, both ready and known:

- Regent Lift Terminus, location.regent_lift_terminus, coordinates 0, 3. Privilege checked by seal, bloodline, and breath allowance. Factions: Spire Regents, Velvet Circuit. Hidden: service crawl behind air scrubbers bypasses the seal reader.
- Sepulcher Vault, location.sepulcher_vault, coordinates 1, 2. Reliquary clinic, flesh and debt and memory and chrome in devotional accounting. Factions: Chrome Sepulcher, Spire Regents. Hidden: stored implants hold confessions from clients still publicly alive.

Sintered Barrens, both ready, known false, expansion world:

- Shardwind Gate, location.shardwind_gate, coordinates negative 3, negative 1. Cracked checkpoint, toll paid in filters, water, or names. Factions: Municipal Enclosure, Bone Dust Reclaimers. Hidden: unregistered crawl into old municipal storm maps.
- Bone Filter Fields, location.bone_filter_fields, coordinates negative 4, negative 2, radius 12. Pale filter frames strain ash, teeth, slag, and evidence. Factions: Bone Dust Reclaimers, Helix Furnace Combine. Hidden: one row catching stamped bone tags from a Helix purge site.

Echo Helix Spire, both draft, known false, bespoke only, expansion world:

- Helix Research Platform, location.helix_research_platform, coordinates 2, 4, radius 8. Suspended lab deck, illegal augment trials. Factions: Helix Ascendants, Chrome Sepulcher. Hidden: backup archive holds the succession experiment behind the voices.
- Falling Spiral Hab, location.falling_spiral_hab, coordinates 3, 3. Tilted residential spiral settling away from safety. Factions: Spire Regents, Velvet Circuit. Hidden: sinking because lower supports are hollowed for a hidden lift route.

Gravewater Sump has no location yet. Every other region has exactly two. The sump is the obvious next location batch or gap fill candidate: a ferry dock, a bone dock, a sluice shrine.

## Schema as authored

Fields: id, type, name, status, known, basicInfo, x and y, radius, region wiki link plus regionId, complexityType complex on all ten, detailType detailed on all ten, areas empty map on all ten, factions plus factionIds parallel arrays, visualTags four per location, hiddenInfo string, export flags, tags. Body: basicInfo, Scene Pressures list, hidden info callout.

Notes:

- VisualTags are the strongest field in the batch. Four concrete images per location, red gantries and quota sirens, blank signs and memory stalls, armed valets and altitude permits. Renderer guidance already authored. Proposal: visualTags are mandatory, minimum three, and scene narration must spend at least one per scene.
- Scene Pressures split like everything else. Expansion four carry specific pressures: toll demand, clogging filters, lab lockdown, structural groan. Core six carry identical boilerplate: witnesses, bad air, faction demand, time pressure, something expensive breaking. Boilerplate detection warning applies, and the expansion lists are the template.
- Radius runs 8 to 12 against Location Settings simple radius 2 and complex radius 6. Authored locations exceed the settings scale. Either radius means scene footprint in different units, or settings values are Voyage residue. Proposal: radius is footprint for encounter generation, complexityType drives scene structure, settings radii retire or rescale.
- Areas empty map everywhere. Sub location structure promised, unused. Either complex locations should name areas, Furnace Nine gantries and bleed valve gallery, or the field retires like startingItems and imageUrl. Three empty fields across three types now. One schema cleanup pass should decide all three together.
- Red Ledger Countinghouse has one faction, breaking the two faction pattern. It works fictionally, the Ledger Guild needs no rival inside its own countinghouse, but quest recipe conflicting interests must then come from a visitor, a debtor, or the Null Exchange next door. Validator: one faction location needs a stated override or a paired rival location.
- Hidden facts chain beautifully across notes. Furnace Belt falsified reports, Furnace Nine stripped valves, Boltroom pressure map proving negligence: three facts, one investigation. Echo Helix voices, Research Platform archive: origin and evidence. Sintered Barrens purge sites, Bone Filter Fields bone tags: site and proof. HiddenInfo conversion to fact level should link chain partners explicitly.

## Scene assembly proposal

A location note plus adopted systems assembles a scene packet: basicInfo and visualTags for the Renderer, scene pressures for the Director, factionIds for faction agents, hidden fact with reveal conditions for the GM side, coordinates and radius for route pressure, known flag for player facing naming. Toll Trouble playtest can now run at Red Ledger Countinghouse or Null Exchange with real authored material instead of invented anchors, though Toll Gate 17-Black itself has not arrived as a location note.

## Validator additions proposed

- RegionId resolves, coordinates within one step of region coordinates or override stated.
- VisualTags minimum three, no duplicates across locations in the same region.
- Scene Pressures specific per location, boilerplate warning.
- Areas either populated for complex locations or field retired schema wide.
- One faction locations carry override reason.
- Draft locations only in draft regions or with stated reason, matching Echo Helix pattern.
- Hidden fact chain links resolve when conversion lands.

Audit after assembly: corpus 66 objects, zero errors, 59 ready, 7 draft, gap targets still eleven factions.
