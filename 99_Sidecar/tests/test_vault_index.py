from pathlib import Path

from vantarum_sidecar.frontmatter_io import save_markdown
from vantarum_sidecar.vault_index import VaultIndex


def _note(path: Path, object_id: str, object_type: str, name: str) -> None:
    save_markdown(
        path,
        {
            "id": object_id,
            "type": object_type,
            "name": name,
            "status": "ready",
            "known": True,
            "export": {"voyage": True, "bespoke": True},
            "tags": [f"vantarum/{object_type}"],
        },
        f"# {name}\n",
    )


def test_duplicate_names_across_types_warn_not_fail(tmp_path: Path) -> None:
    _note(tmp_path / "Resources" / "wounds.md",
          "resource.wounds", "resource", "wounds")
    _note(tmp_path / "Attributes" / "wounds.md",
          "attribute.wounds", "attribute", "wounds")

    index = VaultIndex(tmp_path).build()

    assert len(index.find_by_name("wounds")) == 2
    assert index.find_one(
        "resource", "wounds").metadata["id"] == "resource.wounds"
    assert index.find_one(
        "attribute", "wounds").metadata["id"] == "attribute.wounds"
    assert index.warnings


def test_templates_sidecar_and_customizations_are_skipped(tmp_path: Path) -> None:
    _note(tmp_path / "08_Templates" / "Template.md",
          "template.bad", "template", "Template")
    _note(tmp_path / "99_Sidecar" / "README.md", "config.bad", "config", "Bad")
    save_markdown(
        tmp_path / ".github" / "skills" / "example" / "SKILL.md",
        {"name": "example", "description": "A Copilot skill."},
        "# Example Skill\n",
    )
    _note(tmp_path / "00_System" / "Good.md", "config.good", "config", "Good")

    index = VaultIndex(tmp_path).build()

    assert list(index.by_id) == ["config.good"]
