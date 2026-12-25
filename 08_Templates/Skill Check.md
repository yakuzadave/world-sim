---
id: skill_check.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: skill_check
name: "<% tp.file.title %>"
status: draft
known: false
skill: ""
ability: ""
modifier: 0
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/skill_check
---

# <% tp.file.title %>

## Skill Check Details
- **Skill:** <% tp.frontmatter.skill %>
- **Ability:** <% tp.frontmatter.ability %>
- **Modifier:** <% tp.frontmatter.modifier %>

## Roll
- **Formula:** `1d20 + <% tp.frontmatter.modifier %>`
- **Result:** 

## Outcome
- **Success / Failure:** 
- **Notes:** 

## Hidden Info
> [!secret]
>
