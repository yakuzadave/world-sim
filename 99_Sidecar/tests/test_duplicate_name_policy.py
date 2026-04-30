from __future__ import annotations

from pathlib import Path

from vantarum_sidecar.frontmatter_io import save_markdown
from vantarum_sidecar.validator import validate_vault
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


def test_allowed_duplicate_names_do_not_fail_warnings_as_errors(tmp_path: Path) -> None:
    save_markdown(
        tmp_path / "01_Rules" / "Resources" / "wounds.md",
        _base("resource.wounds", "resource", "wounds")
        | {
            "initialValue": 4,
            "maxValue": 4,
            "rechargeRate": 0,
            "restRechargeMultiplier": 0,
            "gainPerLevel": 1,
            "isHealth": True,
            "color": "#ef4444",
            "resourceClass": "character_resource",
        },
        "# wounds\n",
    )
    save_markdown(
        tmp_path / "01_Rules" / "Attributes" / "wounds.md",
        _base("attribute.wounds", "attribute", "wounds")
        | {
            "displayName": "Wounds",
            "shortName": "W",
            "defaultValue": 3,
            "maxStartingValue": 5,
            "lowThreshold": 2,
            "modifierAmount": 1,
        },
        "# wounds\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Validation Settings.md",
        _base("system.validation_settings", "config", "Validation Settings")
        | {
            "settingsSection": "validationSettings",
            "settings": {
                "duplicateDisplayNames": {
                    "allowed": [
                        {
                            "name": "wounds",
                            "types": ["attribute", "resource"],
                            "ids": ["attribute.wounds", "resource.wounds"],
                        }
                    ]
                }
            },
            "export": {"voyage": False, "bespoke": True},
        },
        "# Validation Settings\n",
    )

    report = validate_vault(VaultIndex(
        tmp_path).build(), warnings_as_errors=True)

    assert report.ok, report.errors
    assert not report.warnings


def test_flat_allowed_duplicate_names_setting_is_supported(tmp_path: Path) -> None:
    save_markdown(
        tmp_path / "01_Rules" / "Resources" / "wounds.md",
        _base("resource.wounds", "resource", "wounds")
        | {
            "initialValue": 4,
            "maxValue": 4,
            "rechargeRate": 0,
            "restRechargeMultiplier": 0,
            "gainPerLevel": 1,
            "isHealth": True,
            "color": "#ef4444",
            "resourceClass": "character_resource",
        },
        "# wounds\n",
    )
    save_markdown(
        tmp_path / "01_Rules" / "Attributes" / "wounds.md",
        _base("attribute.wounds", "attribute", "wounds")
        | {
            "displayName": "Wounds",
            "shortName": "W",
            "defaultValue": 3,
            "maxStartingValue": 5,
            "lowThreshold": 2,
            "modifierAmount": 1,
        },
        "# wounds\n",
    )
    save_markdown(
        tmp_path / "00_System" / "Validation Settings.md",
        _base("config.validation_settings", "config", "Validation Settings")
        | {
            "settingsSection": "validationSettings",
            "settings": {
                "allowedDuplicateNames": ["resource.wounds", "attribute.wounds"],
                "duplicateNamePolicy": "warn",
            },
            "export": {"voyage": False, "bespoke": True},
        },
        "# Validation Settings\n",
    )

    report = validate_vault(VaultIndex(
        tmp_path).build(), warnings_as_errors=True)

    assert report.ok, report.errors
    assert not report.warnings


def test_templates_and_sidecar_files_remain_skipped(tmp_path: Path) -> None:
    save_markdown(tmp_path / "08_Templates" / "Template.md",
                  _base("template.bad", "template", "Bad"), "# Bad\n")
    save_markdown(tmp_path / "99_Sidecar" / "README.md",
                  _base("config.bad", "config", "Bad"), "# Bad\n")
    save_markdown(tmp_path / "00_System" / "Good.md",
                  _base("config.good", "config", "Good"), "# Good\n")

    index = VaultIndex(tmp_path).build()

    assert list(index.by_id) == ["config.good"]
