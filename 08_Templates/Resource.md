---
id: resource.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: resource
name: "<% tp.file.title %>"
status: draft
known: true
resourceClass: character_resource
initialValue: 4
maxValue: 4
gainPerLevel: 1
rechargeRate: 1
restMultiplier: 2
isHealth: false
color: ""
contributors: []
thresholds: []
reliefActions: []
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/resource
---

# <% tp.file.title %>
## Description
> [!info] What this resource represents and what spends it.

## Recovery
How it returns, and what it costs.

## Thresholds
Pressure clocks only. What fiction fires at 3, 6, and 10.
