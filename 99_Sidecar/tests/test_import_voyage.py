from pathlib import Path

from vantarum_sidecar.import_voyage import GENERATED_MARKER, import_voyage_json
from vantarum_sidecar.validator import validate_vault
from vantarum_sidecar.vault_index import VaultIndex


def test_importing_mini_voyage_creates_expected_notes(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "fixtures" / "mini_voyage.json"

    report = import_voyage_json(tmp_path, fixture, mode="overwrite")

    assert report.changed > 0
    location = tmp_path / "02_World" / "Locations" / "Toll Gate 17-Black.md"
    faction = tmp_path / "03_Factions" / "Municipal Enclosure.md"
    assert location.exists()
    assert faction.exists()
    assert GENERATED_MARKER in location.read_text(encoding="utf-8")

    index = VaultIndex(tmp_path).build()
    assert index.by_id["location.toll_gate_17_black"].metadata["regionId"] == "region.redmarket"
    assert "faction.municipal_enclosure" in index.by_id["region.redmarket"].metadata["factionIds"]
    assert validate_vault(index).ok


def test_create_only_skips_existing_notes(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "fixtures" / "mini_voyage.json"
    import_voyage_json(tmp_path, fixture, mode="overwrite")

    report = import_voyage_json(tmp_path, fixture, mode="create-only")

    assert report.skipped
    assert not report.created


def test_merge_reuses_existing_stable_ids(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "fixtures" / "mini_voyage.json"
    import_voyage_json(tmp_path, fixture, mode="overwrite")

    report = import_voyage_json(tmp_path, fixture, mode="merge")
    index = VaultIndex(tmp_path).build()

    assert report.updated
    assert "resource.wounds" in index.by_id
    assert "resource.wounds_2" not in index.by_id
    assert "location.toll_gate_17_black" in index.by_id
    assert "location.toll_gate_17_black_2" not in index.by_id
    assert validate_vault(index).ok
