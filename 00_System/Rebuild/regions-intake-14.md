---
id: vantarum.intake.regions_14
type: intake
name: Vantarum Regions Intake
status: draft
known: true
source_batch: region_examples_6
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/region
---

# Vantarum Regions Intake

Six region examples received on 2026-12-25, assembled into corpus/02_World/Regions. Intake and route proposal, not canon changes.

## Inventory

Ready, known true, Voyage export true, the core four:

- Redmarket, region.redmarket, coordinates 1, negative 1. Crowded trade region, everything has two prices and every witness has a buyer. Factions: Ledger Guild, Municipal Enclosure, Null Cartel. Hidden: drainage tunnels move medicine, fugitives, and bodies.
- Furnace Belt, region.furnace_belt, coordinates negative 1, 0. Furnaces, conveyors, salvage yards, worker barracks. Factions: Helix Furnace Combine, Free Coil Union, Bone Dust Reclaimers. Hidden: pressure reports falsified to hide imminent structural failure.
- Gravewater Sump, region.gravewater_sump, coordinates negative 2, negative 2. Drowned underworks, black canals, bone docks, poisoned salvage. Factions: Gravewater Kin, Null Cartel. Hidden: sump level managed deliberately to expose something below the old lock gates.
- Spireline, region.spireline, coordinates 0, 2. Vertical transit and privilege corridor, elevation is law made visible. Factions: Spire Regents, Velvet Circuit, Chrome Sepulcher. Hidden: maintenance shaft reaches private regent lifts during power dips.

Expansion pair:

- Sintered Barrens, region.sintered_barrens, coordinates negative 4, negative 1, status ready, known false, Voyage export true, expansion world tag. Ash plain beyond municipal patrol. Factions: Bone Dust Reclaimers, Helix Furnace Combine. Hidden: ash storms expose sealed purge sites.
- Echo Helix Spire, region.echo_helix_spire, coordinates 2, 3, status draft, known false, bespoke only, expansion world tag. Half abandoned research district. Factions: Helix Ascendants, Chrome Sepulcher, Velvet Circuit. Hidden: recorded voices from a failed succession experiment repeat during brownouts.

Echo Helix Spire draft status matches Expansion Design Notes holding it draft and bespoke only. Sintered Barrens ready matches its promotion. Status discipline holds across sections.

## Schema as authored

Fields: id, type, name human, status, known, basicInfo, x and y coordinates, realm wiki link plus realmId, factions wiki list plus factionIds parallel list, hiddenInfo string, imageUrl empty, export flags, tags. Body: basicInfo repeated, texture section, hidden info callout repeating the frontmatter string.

Notes:

- Coordinates give the hive a map. Y reads as elevation and privilege: Spireline and Echo Helix high, Gravewater and Redmarket low, Furnace Belt at zero. X reads as industrial west against trade and research east. Sintered Barrens far west beyond patrol fits negative 4.
- Faction relationships use parallel arrays, wiki links and IDs in matching order. Order coupling is fragile. Proposal: one list of objects with link and ID pairs, or IDs only with names resolved at compile. Validator must check both arrays same length and same order until then.
- HiddenInfo is a plain string here, while adopted defaults call for fact level hidden info with ID, audience, reveal conditions, and reveal text. Each region hidden string is one clean fact, ready to convert. Reveal routes suggest themselves: tunnels discovered by following a fugitive, falsified reports by Hazard Scan in the Belt, sump management by watching water levels, shaft access during a power dip, purge sites after an ash storm, voices during a brownout.
- Public Texture is identical boilerplate on the core four, same drift as skill Use When. Expansion regions carry distinct texture. The core four deserve the same treatment, one concrete sentence each about bargaining, hiding, bleeding, and choosing in that specific place.
- ImageUrl empty everywhere. Either art pipeline fills it or the field retires, same call as skill startingItems.
- Known false on Sintered Barrens despite ready status. Known reads as player facing discovery state, status as authoring readiness. Two different axes sharing one note is fine, but campaign state should own discovery, not the region note. Proposal: known in the note means known at campaign start, campaign state overrides after.

## Faction web

Eleven factions referenced across regions, none received yet: Ledger Guild, Municipal Enclosure, Null Cartel, Helix Furnace Combine, Free Coil Union, Bone Dust Reclaimers, Gravewater Kin, Spire Regents, Velvet Circuit, Chrome Sepulcher, Helix Ascendants. Plus realm.vantarum_hive referenced by all six.

Overlap is the design. Null Cartel bridges Redmarket and Gravewater, trade to smuggling. Chrome Sepulcher bridges Spireline and Echo Helix, privilege to experiment. Velvet Circuit bridges Spireline and Echo Helix too, a second thread on the same route with different interests. Bone Dust Reclaimers and Helix Furnace Combine both bridge Furnace Belt and Sintered Barrens, labor and ownership reaching into the ash. Every region has at least two factions, satisfying the quest recipe conflicting interests ingredient at region level before locations even arrive.

Audit after assembly: corpus 55 objects, zero errors, 12 gap targets, eleven factions plus the realm. Factions are now unambiguously the next section the graph wants.

## Route graph proposal

Adopted defaults: locations form a route graph, distance is pressure, routes name an owner, a toll, and hazards. Region coordinates seed the graph. Manhattan distance between coordinates, scaled, gives travel pressure bands:

- Redmarket to Furnace Belt: distance 3, local, toll road through Ledger and Combine checkpoints.
- Furnace Belt to Gravewater Sump: distance 3, local, sluice stairs and bone dock ferries.
- Furnace Belt to Spireline: distance 3, local, worker lifts with privilege checks.
- Redmarket to Spireline: distance 4, cross district, the climb from market to law.
- Gravewater Sump to Sintered Barrens: distance 3, local but hazardous, ash shore and clogged masks.
- Furnace Belt to Sintered Barrens: distance 4, cross district, salvage road beyond patrol.
- Spireline to Echo Helix Spire: distance 3, local, service corridors and brownout risk.

Each route wants an owner faction, a toll in scrip, favor, or inspection, and a hazard tied to a clock: heat at checkpoints, toxicity in sump and ash, rumor in Redmarket. Locations, when they arrive, should hang off regions as nodes with route edges, not float as a list.

## Validator additions proposed

- Coordinates unique per realm, no two regions share a point.
- Factions and factionIds arrays equal length, order matched, IDs resolve or report as section gaps.
- HiddenInfo converts to fact level structure before campaign use, string form allowed only in draft authoring.
- Ready region has at least two factions or a stated override, per quest recipe.
- Public Texture differs per region, boilerplate detection warning.
- ImageUrl empty is a warning until the art call is made.
