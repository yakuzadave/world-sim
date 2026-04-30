from pathlib import Path

from vantarum_sidecar.frontmatter_io import save_markdown
from vantarum_sidecar.validator import validate_vault
from vantarum_sidecar.vault_index import VaultIndex


BASE_EXPORT = {"voyage": True, "bespoke": True}


def _base(object_id: str, object_type: str, name: str) -> dict[str, object]:
    return {
        "id": object_id,
        "type": object_type,
        "name": name,
        "status": "ready",
        "known": True,
        "export": BASE_EXPORT,
        "tags": [f"vantarum/{object_type}"],
    }


def test_duplicate_ids_fail_validation(tmp_path: Path) -> None:
    save_markdown(tmp_path / "A.md",
                  _base("config.same", "config", "A"), "# A\n")
    save_markdown(tmp_path / "B.md",
                  _base("config.same", "config", "B"), "# B\n")

    report = validate_vault(VaultIndex(tmp_path).build())

    assert any("Duplicate id" in error for error in report.errors)


def test_skill_location_and_faction_references_resolve(tmp_path: Path) -> None:
    save_markdown(
        tmp_path / "Attributes" / "movement.md",
        _base("attribute.movement", "attribute", "movement"),
        "# movement\n",
    )
    save_markdown(
        tmp_path / "Skills" / "Clamber.md",
        _base("skill.clamber", "skill", "Clamber")
        | {"skillType": "utility", "attribute": "movement", "attributeId": "attribute.movement"},
        "# Clamber\n",
    )
    save_markdown(
        tmp_path / "Realms" / "Vantarum Hive.md",
        _base("realm.vantarum_hive", "realm",
              "Vantarum Hive") | {"basicInfo": ""},
        "# Vantarum Hive\n",
    )
    save_markdown(
        tmp_path / "Regions" / "Redmarket.md",
        _base("region.redmarket", "region", "Redmarket")
        | {
            "x": 0,
            "y": 0,
            "realm": "[[Vantarum Hive]]",
            "realmId": "realm.vantarum_hive",
            "factions": [],
            "factionIds": [],
            "hiddenInfo": "",
            "imageUrl": "",
        },
        "# Redmarket\n",
    )
    save_markdown(
        tmp_path / "Factions" / "Ledger Guild.md",
        _base("faction.ledger_guild", "faction", "Ledger Guild")
        | {
            "known": False,
            "factionType": "major",
            "values": ["debt"],
            "conflicts": [],
            "conflictIds": [],
            "signature": "Red ledgers.",
        },
        "# Ledger Guild\n",
    )
    save_markdown(
        tmp_path / "Locations" / "Toll Gate.md",
        _base("location.toll_gate", "location", "Toll Gate")
        | {
            "x": 0,
            "y": 0,
            "radius": 10,
            "region": "[[Redmarket]]",
            "regionId": "region.redmarket",
            "complexityType": "complex",
            "detailType": "detailed",
            "areas": {},
            "factions": ["[[Ledger Guild]]"],
            "factionIds": ["faction.ledger_guild"],
            "visualTags": [],
            "hiddenInfo": "",
        },
        "# Toll Gate\n",
    )

    report = validate_vault(VaultIndex(tmp_path).build())

    assert report.ok, report.errors
