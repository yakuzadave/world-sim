---
export:
  bespoke: true
  voyage: false
id: system.schema_notes
known: true
name: Schema Notes
status: ready
tags:
- vantarum/config
- vantarum/system
- vantarum/schema
type: config
---

# Schema Notes

Every game object gets one Markdown file.

## Baseline Object Metadata

```yaml
id: stable.machine_id
type: object_type
name: Human Name
status: draft
known: false
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/type
```

## Relationship Pattern

Humans get wiki links. Machines get stable IDs.

```yaml
region: "[[Redmarket]]"
regionId: region.redmarket
```
