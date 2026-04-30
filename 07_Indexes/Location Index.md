---
export:
  bespoke: false
  voyage: false
id: index.locations
known: true
name: Location Index
status: ready
tags:
- vantarum/index
type: index
---

# Location Index

```dataview
TABLE region, factions, known, status
FROM "02_World/Locations"
WHERE type = "location"
SORT region ASC, name ASC
```
