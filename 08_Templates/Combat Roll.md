---
id: combat_roll.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: combat_roll
name: "<% tp.file.title %>"
status: draft
known: false
weapon: ""
target: ""
damage: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/combat_roll
---

# <% tp.file.title %>

## Attack Roll
- **Weapon:** <% tp.frontmatter.weapon %>
- **Target:** <% tp.frontmatter.target %>
- **Attack Bonus:** 
- **Roll:** `1d20 + ...`

## Damage Roll
- **Damage Formula:** <% tp.frontmatter.damage %>
- **Roll:** `...`

## Result
- **Hit / Miss:** 
- **Damage Dealt:** 

## Hidden Info
> [!secret]
>
