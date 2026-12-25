---
id: vantarum.intake.realm_15
type: intake
name: Vantarum Realm Intake
status: draft
known: true
source_batch: realm_example_1
received: 2026-12-25
tags:
  - vantarum/intake
  - vantarum/realm
---

# Vantarum Realm Intake

One realm example received on 2026-12-25: Vantarum Hive, realm.vantarum_hive, status ready, known true, Voyage and bespoke export true. Assembled into corpus/02_World.

BasicInfo carries the thesis in one line: the vertical industrial city where clean air, heat, law, debt, and space are sold as privileges. Body adds the district list: furnace districts, markets, spires, underworks, sump canals, forgotten infrastructure. The two lines differ, which is good. BasicInfo is the pitch, body is the inventory.

Schema is minimal: id, type, name, status, known, basicInfo, export, tags. No coordinates, no faction list, no hiddenInfo, no imageUrl. Realm is a container, and the note behaves like one.

What the realm level should own in the bespoke layer, proposal:

- Region list derived by query, every region whose realmId matches, never hand maintained.
- Realm wide clocks or conditions if they ever exist, such as ash storm season or power rationing, distinct from character heat and toxicity.
- Realm hidden facts at campaign scale, the truths no single region owns.
- Export root: Voyage bundle compiles from realm down through regions to locations.

Audit after assembly: corpus 56 objects, zero errors, 21 references resolved, 11 gap targets, all factions. The realm gap from regions intake is closed.
