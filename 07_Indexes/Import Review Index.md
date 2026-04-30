---
export:
  bespoke: false
  voyage: false
id: index.import_review
known: true
name: Import Review Index
status: ready
tags:
  - vantarum/index
  - vantarum/import
type: index
---

# Import Review Index

## Needs Review or Imported Metadata

```dataview
TABLE type, status, sourceKey, needs_review, reviewReasons
FROM "00_System" OR "01_Rules" OR "02_World" OR "03_Factions" OR "04_Characters" OR "05_Player" OR "06_Campaigns"
WHERE needs_review OR sourceKey OR contains(tags, "vantarum/import")
SORT needs_review DESC, type ASC, name ASC
```

## Needs Review Only

```dataview
TABLE type, status, file.folder, reviewReasons
FROM ""
WHERE needs_review OR status = "needs_review"
SORT type ASC, name ASC
```