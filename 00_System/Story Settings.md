---
id: system.story_settings
type: config
name: Story Settings
status: ready
known: true
settingsSection: storySettings
settings:
  worldBackground: |
    Vantarum Hive rises from the poisoned world of Kharon VI like a continent of metal stacked into the clouds. Its upper spires house regents, guild magnates, oath-brokers, and families who inherit air so clean they never notice it. Below them, the mid-stack manufactoria burn day and night, feeding the city with weapons, filters, rails, corpse-starch, machine parts, and lies. Below that, the underworks sprawl through forgotten decks, flooded sump cathedrals, dead transit arteries, illegal shrines, rust markets, hab warrens, and gang-held corridors where law is a rumor with a gun.

    The city is old enough to have buried several versions of itself. Most residents never see the sky. They know the world through lumen strips, warning bells, pressure doors, freight lifts, ration stamps, heat shimmer, bad air, and territory signs painted over older blood. Life runs on scrip, favors, water rights, ammunition, medical credit, and the fragile belief that tomorrow's shift will not kill you.

    The player begins as a person with more need than safety. They might be a ganger, scavenger, failed noble, guild apprentice, rogue medic, ash-runner, municipal enforcer, pit fighter, data-clerk, tech-heretic, prophet, hired gun, or underhive nobody with one useful skill. Their story is not about saving the galaxy. It is about surviving the machine, gaining leverage, choosing loyalties, and deciding what kind of person they become when every ladder is greased with someone else's blood.
  questGenerationGuidance: |
    Generate quests as jobs, favors, disputes, investigations, raids, rescues, bargains, pilgrimages, sabotage runs, recovery missions, political maneuvers, or survival problems.
    Each quest should include:
    - a concrete client or pressure
    - a location with a practical obstacle
    - at least two factions or NPCs with conflicting interests
    - a noncombat route such as negotiation, stealth, repair, forgery, intimidation, blackmail, medicine, performance, or trade
    - a consequence that changes reputation, territory, resources, access, or relationships
    Avoid epic destiny unless the player earns that scale through play. Start with street-level stakes and let larger machinery emerge.
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/settings
---

# Story Settings

Canonical reconstruction of the real Voyage `storySettings` section.

## Notes

This config note preserves narrator-facing setting and quest guidance. Player-facing quickstarts should summarize this material rather than duplicate the full payload.