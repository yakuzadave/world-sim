---
id: item.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: item
name: "<% tp.file.title %>"
status: draft
known: false
category: Tool
slot: ""
valueScrip: 0
damage: ""
damageType: ""
armor: 0
uses: 0
faction: ""
factionId: ""
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/item
---

# <% tp.file.title %>
## Description
> [!info] What it looks like, who makes it, what it smells of.

## Use
-

## Cost Of Ownership
Permits, maintenance, ammunition, filters, debt.

## Hidden Info
> [!secret]
>
