---
id: attribute.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: attribute
name: "<% tp.file.title %>"
status: draft
known: true
displayName: ""
shortName: ""
defaultValue: 3
lowThreshold: 2
maxStartingValue: 5
modifierAmount: 1
modifiesResource: ""
modifiesResourceId: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/attribute
---

# <% tp.file.title %>
## Definition
One sentence. What this attribute governs at the table.

## Low Trait
What value 2 or below looks like in play.

## High Trait
What value 5 looks like in play.
