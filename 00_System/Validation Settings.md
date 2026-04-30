---
id: system.validation_settings
type: config
name: Validation Settings
status: ready
known: true
settingsSection: validationSettings
settings:
  allowedDuplicateNames:
    - resource.wounds
    - attribute.wounds
  duplicateNamePolicy: warn
  duplicateIdPolicy: error
  duplicateTypeNamePolicy: error
  unresolvedLinkPolicy: error
  duplicateDisplayNames:
    allowed:
      - name: wounds
        types:
          - attribute
          - resource
        ids:
          - attribute.wounds
          - resource.wounds
        reason: Wounds is intentionally both a Warhammer-style attribute and a health resource.
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/validation
---

# Validation Settings

This note records validation policy that is deliberate rather than accidental.

## Allowed Duplicate Display Names

- `wounds` may appear as both `attribute.wounds` and `resource.wounds`.
- Duplicate stable IDs are still errors.
- Duplicate `(type, name)` pairs are still errors.
- Other cross-type display-name duplicates should continue to surface as warnings.

All other duplicate display names should continue to surface during validation.