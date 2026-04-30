---
export:
  bespoke: false
  voyage: false
id: index.regions
known: true
name: Region Index
status: ready
tags:
- vantarum/index
type: index
---

# Region Index

```dataview
TABLE x, y, realm, factions, status
FROM "02_World/Regions"
WHERE type = "region"
SORT y DESC, x ASC
```
