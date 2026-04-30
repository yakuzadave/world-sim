from pathlib import Path

from vantarum_sidecar.compiler import compile_runtime_bundle, compile_voyage_export, write_json
from vantarum_sidecar.import_voyage import import_voyage_json
from vantarum_sidecar.vault_index import VaultIndex


def test_compiling_imported_notes_produces_valid_sections(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "fixtures" / "mini_voyage.json"
    import_voyage_json(tmp_path, fixture, mode="overwrite")
    index = VaultIndex(tmp_path).build()

    runtime = compile_runtime_bundle(index)
    voyage = compile_voyage_export(index)

    assert "location.toll_gate_17_black" in runtime["objects"]
    assert "resourceSettings" in voyage
    assert "attributeSettings" in voyage
    assert "Toll Gate 17-Black" in voyage["locations"]
    assert voyage["locations"]["Toll Gate 17-Black"]["region"] == "Redmarket"

    output = tmp_path / "09_Exports" / "voyage_export.json"
    write_json(output, voyage)
    assert output.exists()
