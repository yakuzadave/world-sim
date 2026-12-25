---
id: vantarum.intake.items_26
type: intake
name: Vantarum Items Intake
status: draft
known: true
source_batch: items_3
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/item
---

# Vantarum Items Intake

Three authored item examples received 2026-12-25, assembled verbatim into corpus/05_Player/Items. Corpus 112 objects, ten items, zero audit errors.

## Authored schema

- cost, small scale. Breath Mask 2, Punch-Card Relay Key 3, Shock Maul 4. Reads as cost band, not scrip price.
- effects, list of one plain sentence each. Effect stated as table outcome, not numeric bonus.
- itemType, gear, weapon, tool. Lowercase, simpler than Item Settings categories.
- rarity, common, uncommon, restricted. Restricted is legal status wearing rarity clothes, exactly right for hive.
- status ready, known true, Voyage and bespoke export true.

## Examples

- Breath Mask, gear, common, cost 2. Reduce one bad-air complication when filters are fresh. Pairs with filter canister draft, mask is platform, canister is consumable.
- Shock Maul, weapon, restricted, cost 4. Threatens stamina or wounds depending on force and armor. Municipal Enclosure signature made object, wounds discipline in one line, force decides resource.
- Punch-Card Relay Key, tool, uncommon, cost 3. Bypass one old municipal relay when matching booth hardware exists. Access item with condition, route and seal bypass economy.

## Reconciliation

Seven draft starting kit items normalized same turn: cost band, effects list, itemType, rarity added, draft fields slot, category, valueScrip, damage, armor, uses kept as bespoke extension proposal. Authored schema is core, draft fields are runtime detail awaiting Dave call.

Cost band proposal: 1 consumable or handful, 2 common gear, 3 uncommon tool or armor, 4 restricted weapon, 5 faction signature or implant. Scrip price derives from band and district, not fixed.

Item template updated in queue. Skill startingItems proposal stands: Medicae grants medicae patch, Chem Resilience grants filter canister, Hazard Scan grants work lamp access.
