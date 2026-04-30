---
id: system.skill_settings
type: config
name: Skill Settings
status: ready
known: true
settingsSection: skillSettings
settings:
  maxSkillLevel: 25
  maxSkillSuccessLevel: 25
  skillXPRewards:
    huge: 150
    large: 100
    small: 40
    medium: 60
  xpFromNewSkill: 200
  trainingCooldown: 10
  skillBonusModifier: 1
  charXPPerSkillLevel: 5
  baseXPFromSkillUpgrade: 125
  skillTypeDifficultyBonus:
    none: 0
    magic: 0
    combat: 0
    utility: 0
  startingXPToLevelUpSkill: 100
  baseChanceToLearnNewSkill: 0.1
  skillLearningBonusModifier: 0.01
  additionalXPRequiredPerSkillLevel: 40
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/settings
---

# Skill Settings

Canonical reconstruction of the real Voyage `skillSettings` section.