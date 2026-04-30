---
id: system.combat_settings
type: config
name: Combat Settings
status: ready
known: true
settingsSection: combatSettings
settings:
  minCombatXP: 1
  baseCombatXP: 90
  abilityCooldown: 25
  abilityBonus: 10
  npcDailyHealingAmount: 4
  damageTypes:
    - ballistic
    - blade
    - blunt
    - explosive
    - fire
    - thermal
    - shock
    - toxin
    - chemical
    - radiation
    - corrosion
    - pressure
    - sonic
    - psychic
    - void
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/settings
---

# Combat Settings

Canonical reconstruction of the real Voyage `combatSettings` section.

## Notes

Damage types are preserved for round-trip integrity. Not every listed damage type is a promoted standalone vault mechanic yet.