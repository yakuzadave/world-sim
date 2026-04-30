---
id: location.furnace_wage_guard
type: location
name: Furnace Wage Guard
status: draft
known: true
basicInfo: A fortified furnace-side wage office where output quotas, accident claims, and heat fines become enforceable debt.
x: -1
y: -1
radius: 8
region: "[[Furnace Belt]]"
regionId: region.furnace_belt
complexityType: complex
detailType: detailed
areas:
  public_counter: Armed clerks stamp quota slips beneath heat-warped glass.
  bond_archive: Locked ledgers record wage advances, safety fines, and permanent debt conversions.
  witness_rail: Workers and supervisors are made to watch contract punishments together.
factions:
  - "[[Ledger Guild]]"
  - "[[Helix Furnace Combine]]"
  - "[[Free Coil Union]]"
factionIds:
  - faction.ledger_guild
  - faction.helix_furnace_combine
  - faction.free_coil_union
visualTags:
  - brass tally gates
  - chain abaci
  - furnace dust
  - red debt stamps
hiddenInfo: Workers who miss three quotas can be moved into permanent debt status; the bond archive currently lists forty-seven such conversions that were never legally witnessed.
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/location
  - expansion/foundation
---

# Furnace Wage Guard

The Furnace Wage Guard sits between the conveyor throat and worker barracks, close enough to the furnaces that every disputed wage slip smells of hot metal. It is where missed shifts, ruined tools, bad air claims, and injury reports are converted into numbers the city agrees to believe.

## Scene Pressures

- A worker begs the crew to recover a confiscated tally strip before it is stamped final.
- A Helix supervisor wants a quota failure blamed on sabotage rather than unsafe machinery.
- A Ledger clerk offers immediate passage through the district in exchange for signing a future debt.
- Heat alarms outside can turn a negotiation into a security lockdown.

## Useful Details

- Public counter clerks never say "punishment"; they say "balance correction."
- The witness rail faces the furnace vents so everyone sweats while the contract is read aloud.
- Free Coil Union sympathizers mark safe ledgers with a single black thumbprint under the hinge.

## Hidden Info

> [!secret]
> Workers who miss three quotas can be moved into permanent debt status; the bond archive currently lists forty-seven such conversions that were never legally witnessed.
