from __future__ import annotations

from pathlib import Path

from vantarum_sidecar.compiler import write_export_report
from vantarum_sidecar.import_voyage import import_voyage_json
from vantarum_sidecar.validator import validate_vault
from vantarum_sidecar.vault_index import VaultIndex


def test_export_report_includes_core_sections(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "fixtures" / "mini_voyage.json"
    import_voyage_json(tmp_path, fixture, mode="overwrite")
    index = VaultIndex(tmp_path).build()
    validation = validate_vault(index)
    output = tmp_path / "09_Exports" / "export_report.md"

    write_export_report(output, index, generated_paths=[
                        tmp_path / "09_Exports" / "runtime_bundle.json"], warnings=validation.warnings)

    report = output.read_text(encoding="utf-8")
    assert "## Object Counts" in report
    assert "## Generated Files" in report
    assert "## Skipped Objects" in report
    assert "## Unresolved Links" in report
    assert "## Warnings" in report
    assert "location:" in report
