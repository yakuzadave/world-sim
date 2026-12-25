---
id: vantarum.synthesis.alias_map_21
type: synthesis
name: Vantarum Alias Map
status: ready
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
---

# Vantarum Alias Map

Full rename applied 2026-12-25 at Dave direction. Old IDs live as aliases on renamed notes and resolve in audit. Old names recorded as formerName. Intake ledgers before this date keep old names as historical record.

## Renames

- faction.null_cartel, Null Cartel, becomes faction.the_unsigned, The Unsigned
- location.null_exchange, Null Exchange, becomes location.the_cold_safe, The Cold Safe
- region.echo_helix_spire, Echo Helix Spire, becomes region.brownout_spire, Brownout Spire
- faction.chrome_sepulcher, Chrome Sepulcher, becomes faction.sepulcher_of_recovered_hands, Sepulcher of Recovered Hands
- faction.velvet_circuit, Velvet Circuit, becomes faction.the_black_switch, The Black Switch
- faction.ledger_guild, Ledger Guild, becomes faction.guild_of_stamped_mercy, Guild of Stamped Mercy
- faction.spire_regents, Spire Regents, becomes faction.white_tile_houses, The White Tile Houses
- location.helix_research_platform, Helix Research Platform, becomes location.succession_archive_platform, Succession Archive Platform
- location.falling_spiral_hab, Falling Spiral Hab, becomes location.hollow_support_hab, Hollow Support Hab
- location.sepulcher_vault, Sepulcher Vault, becomes location.implant_reliquary_vault, Implant Reliquary Vault
- location.regent_lift_terminus, Regent Lift Terminus, becomes location.altitude_seal_terminus, Altitude Seal Terminus
- ability.mind_bulwark, Mind Bulwark, becomes ability.hold_your_name, Hold Your Name
- ability.iron_nerve, Iron Nerve, becomes ability.stand_for_the_bell, Stand for the Bell
- ability.rumor_weave, Rumor Weave, becomes ability.seed_the_market_lie, Seed the Market Lie
- npc.no_face_kel, No-Face Kel, becomes npc.kel_the_unsigned, Kel the Unsigned, gap target renamed in references
- npc.prior_chrome, Prior Chrome, becomes npc.prior_of_the_cold_incense, Prior of the Cold Incense, gap target renamed in references
- faction.helix_ascendants, Helix Ascendants, becomes faction.second_voices, The Second Voices, gap target renamed in references
- location.velvet_switchyard, Velvet Switchyard, becomes location.black_switch_yard, Black Switch Yard, gap target renamed in references. Prose chrome and velvet cleaned to implant steel, polished steel, cloth wrapped.

## Ban list going forward

Null, echo, neon, void, chrome as adjective, velvet as adjective, helix outside the Helix house name, circuit, nexus, prime, ascendant, sentinel, whisper, shadow as filler, quantum, synth, cyber, nova, zenith, obsidian, crimson.

Name from material and institution, local slang and work, numbers, saints, trades, debts. Test: could it appear unchanged in any cyberpunk setting, and could a resident say it while giving directions or asking for credit.

## Tooling

tools/apply_renames.py holds the map and is idempotent in effect, rerunning changes nothing once applied. tools/audit_corpus.py resolves aliases, errors on alias collision with live IDs or double claims. tools/build_corpus.py skips renamed old IDs so uploads cannot resurrect pre-rename files.
