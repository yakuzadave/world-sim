---
id: vantarum.synthesis.naming_audit_20
type: synthesis
name: Vantarum Naming Audit
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
---

# Vantarum Naming Audit

Dave direction on 2026-12-25: improve naming so it is not generic, avoid placeholder words like neon, echo, and null, common LLM seeding vocabulary. Proposal only, nothing renamed yet.

## Naming rules proposed

- Ban list for new names: null, echo, neon, void, chrome as adjective, velvet as adjective, helix outside the Helix house name, circuit, nexus, prime, ascendant, sentinel, whisper, shadow as filler, quantum, synth, cyber, nova, zenith, obsidian, crimson.
- Name from material and institution: what they handle, what they stamp, what they bury, what they sell. Chain abaci, bone sieves, ration pews, stamped scrap tags already in signatures are better name stock than adjectives.
- Name from local slang and work: boltroom, countinghouse, sieve yard, lock, ferry bell. Places people give directions to.
- Numbers, saints, trades, and debts are allowed and encouraged. Furnace Nine, Toll Gate 17-Black, Broke Saint Cantina are the standard.
- Test: could this name appear unchanged in any cyberpunk setting. If yes, rename. Could a resident say it while giving directions or asking for credit. If no, rename.
- One house name may repeat. Helix as a family and combine name is earned. Helix as decoration on a spire, a faction, and a platform is seeding residue.

## Strong names, keep

Chain Choir, Bone Dust Reclaimers, Gravewater Kin, Free Coil Union, Furnace Nine, Union Boltroom, Red Ledger Countinghouse, Bone Filter Fields, Shardwind Gate, Sintered Barrens, Gravewater Sump, Redmarket, Read the Paint, Black Clinic Hands, Jury Rig, Heat Dump, Mournlight Ferry, Sluice Shrine.

These name work, material, or place. They sound spoken.

## Rename candidates, primary proposal first

Factions:

- Null Cartel becomes The Unsigned. Signature is blank masks and unsigned receipts, values erasure and controlled absence. The Unsigned is what residents would call them and what a receipt from them says.
- Chrome Sepulcher becomes Sepulcher of Recovered Hands. Chrome is generic cyberpunk filler, recovered implants and surgical hymns are specific. Prior Chrome leader name also wants review, Prior of the Cold Incense as replacement.
- Velvet Circuit becomes The Black Switch. Signature is soft gloves and black switch keys, hidden fact is a private lift route. Velvet is decoration, switch is the crime.
- Ledger Guild becomes Guild of Stamped Mercy. Signature already carries red ledgers, chain abaci, armed clerks, stamped mercy. Stamped mercy is the setting in two words.
- Spire Regents becomes The White Tile Houses. Signature white tiles, altitude seals, perfumed air. Houses fits bankrupt regent families hiding behind ceremonial access.
- Helix Furnace Combine keeps its name. Helix is the house, Marta Helix leads it, furnace combine is institution. This is the one earned Helix.
- Helix Ascendants, not yet received, becomes The Second Voices. Succession experiment, recorded voices repeating in brownouts. Ascendant is generic uplift vocabulary.
- Municipal Enclosure, not yet received, keep or sharpen to The Enclosure Office. Municipal is bureaucratic in the right way for this setting, enclosure is specific. Low priority.

Regions and locations:

- Echo Helix Spire becomes Brownout Spire. Voices repeat during brownouts, that is the haunting and the schedule. Echo is banned, Helix decoration removed.
- Helix Research Platform becomes Succession Archive Platform. The archive is the secret, research platform is any setting.
- Falling Spiral Hab becomes Hollow Support Hab. Supports hollowed for a hidden lift route is the fact, falling spiral is generic vertigo.
- Null Exchange becomes Unsigned Exchange, or better, The Cold Safe. Hidden fact is duplicates in a cold safe behind a fishmonger stall. Residents would name the safe.
- Sepulcher Vault becomes Implant Reliquary Vault. Confessions inside recovered implants, chrome reliquaries in signature.
- Regent Lift Terminus becomes Altitude Seal Terminus. Altitude seals in signature, seal reader bypass in hidden fact.
- Spireline keep. Plain, directional, spoken. Furnace Belt keep for same reason.

Abilities:

- Mind Bulwark becomes Hold Your Name. Psychic defense as refusing to be renamed, fits name filter and identity themes.
- Iron Nerve becomes Stand for the Bell. Nerve under witness, toll bell and shift bell imagery already in world.
- Rumor Weave becomes Seed the Market Lie. Rumor Spread trigger already uses market lie language.
- Brace for Impact, Toxin Flush, Savvy Trader, Hazard Scan keep. Plain work language.

People named so far:

- No-Face Kel becomes Kel the Unsigned, once faction renames.
- Prior Chrome becomes Prior of the Cold Incense.
- Regent Sol, Sable Venn, Auditor Rusk, Coil Mother Jan, Nessa Gravetide, Cantor Pask, Toma Bone-Dust, Marta Helix keep. Surnames carry trade or place.

## Migration plan if Dave approves

Stable IDs are engine keys, display names are fiction. Two options:

1. Display rename only. Names and wiki links change, IDs stay faction.null_cartel and region.echo_helix_spire forever. Zero breakage, ugly IDs remain in code and exports.
2. Full rename with alias map. New IDs, old IDs recorded as aliases in each note, validator resolves aliases, one migration pass over corpus references, canvases regenerated. Clean going forward, one time cost while corpus is 90 objects and no campaign state exists yet.

Recommendation: full rename now, before items, NPCs, quests, and campaign state multiply references. Alias map stays in index so old documents still resolve. Name filter settings gain the ban list so future seeding is caught by validator warning.

## Validator additions proposed

- Ban list tokens in name field warn, error for null, echo, neon.
- Name must not be adjective plus institution with both words on generic list.
- Repeated house name across unrelated types warns.
- Alias IDs unique and never reused.
