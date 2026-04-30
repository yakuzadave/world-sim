---
id: system.item_settings
type: config
name: Item Settings
status: ready
known: true
settingsSection: itemSettings
settings:
  currencyName: scrip
  itemSlots:
    - slot: head
      category: Armor
      quantity: 1
    - slot: body
      category: Armor
      quantity: 1
    - slot: legs
      category: Armor
      quantity: 1
    - slot: feet
      category: Armor
      quantity: 1
    - slot: hands
      category: Armor
      quantity: 1
    - slot: mainhand
      category: Weapon
      quantity: 1
    - slot: offhand
      category: Weapon
      quantity: 1
    - slot: back
      category: Tool
      quantity: 1
    - slot: belt
      category: Consumable
      quantity: 4
    - slot: implant
      category: Augment
      quantity: 2
  itemCategories:
    - Currency
    - Armor
    - Weapon
    - Tool
    - Consumable
    - Augment
    - Evidence
    - Trade Good
  startingItems:
    - item: patchwork_flak
      quantity: 1
    - item: stub_revolver
      quantity: 1
    - item: filter_canister
      quantity: 2
    - item: medicae_patch
      quantity: 1
    - item: ammo_handful
      quantity: 2
    - item: work_lamp
      quantity: 1
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/settings
---

# Item Settings

Canonical reconstruction of the real Voyage `itemSettings` section.

## Notes

`startingItems` uses normalized machine keys with quantities so legacy string forms can round-trip through a predictable shape.