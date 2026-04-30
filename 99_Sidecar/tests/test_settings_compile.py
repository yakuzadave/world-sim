from __future__ import annotations

from pathlib import Path

from vantarum_sidecar.compiler import compile_voyage_export
from vantarum_sidecar.frontmatter_io import save_markdown
from vantarum_sidecar.vault_index import VaultIndex


def _base(object_id: str, object_type: str, name: str) -> dict[str, object]:
    return {
        "id": object_id,
        "type": object_type,
        "name": name,
        "status": "ready",
        "known": True,
        "export": {"voyage": True, "bespoke": True},
        "tags": [f"vantarum/{object_type}"],
    }


def _config(section: str, settings: dict[str, object]) -> dict[str, object]:
    return _base(f"system.{section.lower()}", "config", section) | {
        "settingsSection": section,
        "settings": settings,
        "export": {"voyage": False, "bespoke": True},
    }


def test_config_notes_compile_to_settings_sections(tmp_path: Path) -> None:
    save_markdown(
        tmp_path / "Attributes" / "movement.md",
        _base("attribute.movement", "attribute", "movement")
        | {
            "displayName": "Movement",
            "shortName": "Mv",
            "defaultValue": 3,
            "maxStartingValue": 5,
            "lowThreshold": 2,
            "modifierAmount": 1,
        },
        "# movement\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Attribute Settings.md",
        _config("attributeSettings", {"pointBuy": {"start": 3}}),
        "# Attribute Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Combat Settings.md",
        _config("combatSettings", {"damageTypes": ["kinetic", "heat"]}),
        "# Combat Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Item Settings.md",
        _config("itemSettings", {"itemTypes": ["gear", "tool"]}),
        "# Item Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Story Settings.md",
        _config("storySettings", {"tone": "industrial pressure"}),
        "# Story Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Skill Settings.md",
        _config("skillSettings", {"maxSkillLevel": 25}),
        "# Skill Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Location Settings.md",
        _config("locationSettings", {"regionSize": 120}),
        "# Location Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Other Settings.md",
        _config("otherSettings", {"maxCharacterLevel": 100}),
        "# Other Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Tip Settings.md",
        _config("tipSettings", {"tipDisplayEnabled": False}),
        "# Tip Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Name Filter Settings.md",
        _config("nameFilterSettings", {"Marcus": {"replacements": ["Kade"]}}),
        "# Name Filter Settings\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Death Settings.md",
        _config("death", {"permadeath": False}),
        "# Death Settings\n",
    )

    voyage = compile_voyage_export(VaultIndex(tmp_path).build())

    assert "movement" in voyage["attributeSettings"]
    assert voyage["attributeSettings"]["pointBuy"] == {"start": 3}
    assert voyage["combatSettings"]["damageTypes"] == ["kinetic", "heat"]
    assert voyage["itemSettings"]["itemTypes"] == ["gear", "tool"]
    assert voyage["storySettings"]["tone"] == "industrial pressure"
    assert voyage["skillSettings"]["maxSkillLevel"] == 25
    assert voyage["locationSettings"]["regionSize"] == 120
    assert voyage["otherSettings"]["maxCharacterLevel"] == 100
    assert voyage["tipSettings"]["tipDisplayEnabled"] is False
    assert voyage["nameFilterSettings"]["Marcus"] == {"replacements": ["Kade"]}
    assert voyage["death"]["permadeath"] is False
