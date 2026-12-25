---
id: scene.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: scene_packet
name: "<% tp.file.title %>"
status: draft
known: false
campaignId: campaign.active_campaign
location: ""
locationId: ""
routeId: ""
factionIds: []
npcIds: []
visibleFactIds: []
hiddenFactIds: []
armedTriggerIds: []
clocks:
  heat: 0
  toxicity: 0
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/scene_packet
---

# <% tp.file.title %>

## Visible Scene
Location visual tags, present NPCs, witnesses, immediate pressure. Renderer sees this section only.

## Stakes
What changes if crew acts, waits, or walks away.

## Hidden GM Notes
> [!secret]
> Hidden facts, chain partners, trigger conditions. Never player text.

## Event Log
Committed events with IDs. Rejected proposals with repair attempt noted.
