---
id: rumor.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: rumor
name: "<% tp.file.title %>"
status: draft
known: false
origin: ""
originId: ""
subject: ""
subjectId: ""
truth: unknown
spreadTo: []
spreadToIds: []
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/rumor
---

# <% tp.file.title %>
## The Rumor
What people are saying, in the words they would use.

## Who Benefits
Who gains if it spreads, who pays if it lands.

## Spread
Where it travels next, and what scene carries it.

## Hidden Info
> [!secret]
> True, false, or load-bearing. Say which.
