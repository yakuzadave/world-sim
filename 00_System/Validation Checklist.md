---
export:
  bespoke: true
  voyage: false
id: system.validation_checklist
known: true
name: Validation Checklist
status: ready
tags:
- vantarum/config
- vantarum/system
- vantarum/validation
type: config
---

# Validation Checklist

Before a session or export:

- Run the Python validator.
- Confirm all IDs are stable and unique.
- Confirm every relationship ID points to an existing note.
- Confirm player-facing notes do not reveal hidden information.
- Confirm Dataview dashboards show expected draft and ready objects.
- Compile the runtime bundle after validation passes.
