---
id: table.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: table
name: "<% tp.file.title %>"
status: draft
known: true
tableKind: encounter
rollFormula: "1d6"
location: ""
locationId: ""
faction: ""
factionId: ""
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/table
---

# <% tp.file.title %>
## Purpose
What question this table answers, and when to roll it.

## Results
| Roll | Outcome | Trigger or faction |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |

## Interpretation
Outcomes name people, machines, routes, or ledgers. No abstract difficulty.

## Hidden Info
> [!secret]
>
