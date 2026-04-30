---
export:
  bespoke: false
  voyage: false
id: index.export_readiness
known: true
name: Export Readiness Index
status: ready
tags:
  - vantarum/index
  - vantarum/export
type: index
---

# Export Readiness Index

## Voyage Export

```dataview
TABLE type, status, known, export.voyage, export.bespoke
FROM "00_System" OR "01_Rules" OR "02_World" OR "03_Factions" OR "04_Characters" OR "05_Player" OR "06_Campaigns"
WHERE export.voyage = true
SORT status ASC, type ASC, name ASC
```

## Bespoke-Only Runtime Content

```dataview
TABLE type, status, known, export.voyage, export.bespoke
FROM "00_System" OR "01_Rules" OR "02_World" OR "03_Factions" OR "04_Characters" OR "05_Player" OR "06_Campaigns"
WHERE export.voyage = false AND export.bespoke = true
SORT status ASC, type ASC, name ASC
```