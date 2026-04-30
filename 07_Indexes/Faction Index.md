---
export:
  bespoke: false
  voyage: false
id: index.factions
known: true
name: Faction Index
status: ready
tags:
- vantarum/index
type: index
---

# Faction Index

```dataview
TABLE factionType, baseLocation, leader, status
FROM "03_Factions"
WHERE type = "faction"
SORT factionType ASC, name ASC
```
