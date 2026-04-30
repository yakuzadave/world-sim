from __future__ import annotations

import json
from pathlib import Path

from vantarum_sidecar.frontmatter_io import save_markdown
from vantarum_sidecar.import_voyage import import_voyage_json
from vantarum_sidecar.validator import validate_vault
from vantarum_sidecar.vault_index import VaultIndex


def test_import_realistic_legacy_variants(tmp_path: Path) -> None:
    source = tmp_path / "legacy_voyage.json"
    source.write_text(
        json.dumps(
            {
                "resourceSettings": {
                    "health": {
                        "name": "wounds",
                        "initialValue": 4,
                        "maxValue": 4,
                        "rechargeRate": 0,
                        "restRechargeMultiplier": 0,
                        "gainPerLevel": 1,
                        "isHealth": True,
                    }
                },
                "aiInstructions": {"generateStory": "ignored by vault import"},
                "attributeSettings": {
                    "movement": {
                        "name": "movement",
                        "displayName": "Movement",
                        "shortName": "Mv",
                        "defaultValue": 3,
                        "maxStartingValue": 5,
                        "lowThreshold": 2,
                    }
                },
                "skills": {
                    "agility_catfall": {
                        "name": "Catfall",
                        "attribute": "movement",
                        "skillType": "utility",
                    }
                },
                "abilities": {
                    "strange_power": {
                        "name": "Strange Power",
                        "requirements": "Catfall",
                        "legacyCost": {"focus": 2},
                    }
                },
                "triggers": {
                    "broken_alarm": {
                        "name": "Broken Alarm",
                        "conditions": "alarm rings",
                        "effects": "guards arrive",
                        "recurring": "yes",
                    }
                },
                "realms": {"Vantarum Hive": {"basicInfo": "A vertical industrial city."}},
                "regions": {
                    "Redmarket": {
                        "realm": "Vantarum Hive",
                        "x": 1,
                        "y": 1,
                        "factions": ["Array Faction"],
                    },
                    "Blank Realm": {
                        "realm": "",
                        "x": 2,
                        "y": 3,
                        "factions": ["Array Faction"],
                    }
                },
                "locations": {
                    "Array Gate": {
                        "region": "Redmarket",
                        "x": 2,
                        "y": 2,
                        "factions": ["Array Faction"],
                    }
                },
                "factions": [
                    {
                        "name": "Array Faction",
                        "factionType": "minor",
                        "baseLocation": "Array Gate",
                        "values": ["entry tolls"],
                        "signature": "Stamped brass permits.",
                    }
                ],
                "combatSettings": {"damageTypes": ["kinetic", "toxic"]},
                "itemSettings": {"itemTypes": ["gear", "tool"], "startingItems": ["patchwork flak"]},
                "storySettings": {"tone": "legacy pressure"},
            }
        ),
        encoding="utf-8",
    )

    report = import_voyage_json(tmp_path, source, mode="merge")
    index = VaultIndex(tmp_path).build()

    assert report.changed > 0
    assert "resource key/name mismatch" in report.schema_variants
    assert "skill key/name mismatch" in report.schema_variants
    assert "factions array form" in report.schema_variants
    assert "legacy ability shape" in report.schema_variants
    assert "legacy trigger shape" in report.schema_variants
    assert (tmp_path / "09_Exports" / "import_report.md").exists()
    assert (tmp_path / "09_Exports" / "import_report.json").exists()

    wounds = index.by_id["resource.wounds"].metadata
    catfall = index.by_id["skill.catfall"].metadata
    location = index.by_id["location.array_gate"].metadata
    blank_realm = index.by_id["region.blank_realm"].metadata
    faction = index.by_id["faction.array_faction"].metadata
    item_settings = index.by_id["system.item_settings"].metadata["settings"]

    assert wounds["sourceKey"] == "health"
    assert catfall["sourceKey"] == "agility_catfall"
    assert blank_realm["realm"] == "[[Vantarum Hive]]"
    assert blank_realm["realmId"] == "realm.vantarum_hive"
    assert location["region"] == "[[Redmarket]]"
    assert location["regionId"] == "region.redmarket"
    assert faction["baseLocation"] == "[[Array Gate]]"
    assert faction["baseLocationId"] == "location.array_gate"
    assert item_settings["startingItems"] == [
        {"item": "patchwork_flak", "quantity": 1}]
    assert index.by_id["ability.strange_power"].metadata["needs_review"] is True
    assert index.by_id["ability.strange_power"].metadata["export"]["voyage"] is False
    assert index.by_id["trigger.broken_alarm"].metadata["needs_review"] is True
    assert validate_vault(index).ok

    report_json = json.loads(
        (tmp_path / "09_Exports" / "import_report.json").read_text())
    assert report_json["sourcePath"] == "legacy_voyage.json"
    assert report_json["mode"] == "merge"
    assert report_json["counts"]["schemaVariants"] >= 5
    assert report_json["unsupportedSections"] == ["aiInstructions"]


def test_import_reuses_existing_path_for_slug_equivalent_names(tmp_path: Path) -> None:
    save_markdown(
        tmp_path / "01_Rules" / "Abilities" / "Jury Rig.md",
        {
            "id": "ability.jury_rig",
            "type": "ability",
            "name": "Jury Rig",
            "status": "ready",
            "known": True,
            "description": "Existing canonical spelling.",
            "requirements": [],
            "bonus": 1,
            "cooldown": 1,
            "export": {"voyage": True, "bespoke": True},
            "tags": ["vantarum/ability"],
        },
        "# Jury Rig\n",
    )
    source = tmp_path / "source.json"
    source.write_text(
        json.dumps(
            {
                "abilities": {
                    "Jury-Rig": {
                        "name": "Jury-Rig",
                        "description": "Source spelling has punctuation.",
                        "requirements": [],
                        "bonus": 10,
                        "cooldown": 20,
                    }
                }
            }
        ),
        encoding="utf-8",
    )

    import_voyage_json(tmp_path, source, mode="merge")
    index = VaultIndex(tmp_path).build()

    assert (tmp_path / "01_Rules" / "Abilities" / "Jury Rig.md").exists()
    assert not (tmp_path / "01_Rules" / "Abilities" / "Jury-Rig.md").exists()
    assert index.by_id["ability.jury_rig"].metadata["name"] == "Jury Rig"
    assert validate_vault(index).ok


def test_keyed_faction_array_form_imports_to_canonical_note(tmp_path: Path) -> None:
    source = tmp_path / "source.json"
    source.write_text(
        json.dumps(
            {
                "realms": {"Vantarum Hive": {"basicInfo": "Hive."}},
                "regions": {"Redmarket": {"realm": "Vantarum Hive", "x": 0, "y": 0}},
                "locations": {"Array Gate": {"region": "Redmarket", "x": 1, "y": 1}},
                "factions": {
                    "Helix Furnace Combine": [
                        {
                            "basicInfo": "An array-wrapped legacy faction.",
                            "baseLocation": "Array Gate",
                            "values": ["heat tithe"],
                            "signature": "Furnace-white seals.",
                        }
                    ]
                },
            }
        ),
        encoding="utf-8",
    )

    report = import_voyage_json(tmp_path, source, mode="merge")
    index = VaultIndex(tmp_path).build()
    faction = index.by_id["faction.helix_furnace_combine"].metadata

    assert "factions keyed array form" in report.schema_variants
    assert faction["name"] == "Helix Furnace Combine"
    assert faction["baseLocation"] == "[[Array Gate]]"
    assert faction["baseLocationId"] == "location.array_gate"
    assert validate_vault(index).ok
