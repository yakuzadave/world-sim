---
id: system.attribute_settings
type: config
name: Attribute Settings
status: ready
known: true
settingsSection: attributeSettings
settings:
  attributeNames:
    - movement
    - weapon_skill
    - ballistic_skill
    - strength
    - toughness
    - wounds
    - initiative
    - attacks
    - leadership
    - cool
    - willpower
    - intellect
  lowAttributeTraits:
    movement: slow, limping, burdened, or poor footing
    weapon_skill: clumsy in melee, poor guard, hesitates up close, or telegraphs attacks
    ballistic_skill: poor shot, shaky aim, wastes ammunition, or struggles at range
    strength: weak grip, underfed, poor leverage, or easily overpowered
    toughness: fragile, bad lungs, low pain tolerance, or easily winded
    wounds: scarred, poor recovery, old injury, or one bad hit from collapse
    initiative: slow reaction, poor balance, tunnel-blind, or late to danger
    attacks: poor follow-through, slow to press advantage, overcommits, or loses momentum
    leadership: low authority, ignored under pressure, unproven, or bad at command
    cool: jumpy, easily rattled, fearful under fire, or breaks formation
    willpower: suggestible, haunted, weak nerve, or susceptible to terror
    intellect: poor technical memory, bad with systems, misses details, or easily misled by complex machinery
  maxStartingAttribute: 5
  lowAttributeThreshold: 2
  attributeBonusModifier: 5
  attributeStatModifiers:
    toughness:
      type: characterResources
      amount: 1
      variable: wounds
    wounds:
      type: characterResources
      amount: 1
      variable: wounds
    movement:
      type: characterResources
      amount: 1
      variable: stamina
    strength:
      type: characterResources
      amount: 1
      variable: stamina
    cool:
      type: characterResources
      amount: 1
      variable: morale
    leadership:
      type: characterResources
      amount: 1
      variable: morale
    willpower:
      type: characterResources
      amount: 1
      variable: focus
    intellect:
      type: characterResources
      amount: 1
      variable: focus
  startingAttributeValue: 3
  startingAttributePoints: 8
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/settings
---

# Attribute Settings

Canonical reconstruction of the real Voyage `attributeSettings` section.

## Notes

Attribute notes remain the canonical per-attribute objects; this config note preserves point-buy and low-attribute guidance for round-trip export.