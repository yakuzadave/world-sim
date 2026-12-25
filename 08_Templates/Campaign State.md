---
id: "campaign.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>"
type: campaign
name: "<% tp.file.title %>"
status: draft
known: true
sessionCount: 0
sceneCount: 0
currentLocationId: ""
currentRouteId: ""
clocks:
  heat: 0
  toxicity: 0
discoveredFactIds: []
suspectedFactIds: []
factionStanding: {}
debts: []
armedTriggerIds: []
triggerCooldowns: {}
characterResources: {}
lastEventId: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
tags:
  - vantarum/campaign
export:
  voyage: false
  bespoke: true
---

# <% tp.file.title %>

## Overview
Brief description of the campaign.

## Current Focus
- 

## Active Pressures
- Heat clock, toxicity clock, faction escalation.

## Open Debts
- Creditor, amount, due condition, collateral.

## Faction Standing Notes
- Standing changes only through committed events.

## Next Pressures
- Renderer sees discovered facts only, suspected facts hinted never confirmed.
