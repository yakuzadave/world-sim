---
id: event.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: event
name: "<% tp.file.title %>"
status: draft
known: true
campaign: "[[Campaign State]]"
campaignId: campaign.active_campaign
sessionId: ""
sceneId: ""
actor: ""
actorId: ""
kind: ""
deltas: []
clockChanges: {}
factIds: []
validatorStatus: proposed
repairAttempts: 0
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/event
---

# <% tp.file.title %>
## Proposal
What the agent proposes, in fiction first.

## Deltas
Typed changes only. Resources, clocks, standing, debts, facts, items.

## Validation
Accepted, repaired, or rejected, with reason code.

## Narration Constraints
What Renderer may say. Visible facts only, hidden facts stay GM side.
