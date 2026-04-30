from __future__ import annotations

from pathlib import Path

from vantarum_sidecar.compiler import compile_runtime_bundle
from vantarum_sidecar.import_voyage import import_voyage_json
from vantarum_sidecar.vault_index import VaultIndex


def test_runtime_bundle_contains_top_level_indexes_and_is_deterministic(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "fixtures" / "mini_voyage.json"
    import_voyage_json(tmp_path, fixture, mode="overwrite")
    index = VaultIndex(tmp_path).build()

    first = compile_runtime_bundle(index)
    second = compile_runtime_bundle(index)

    assert first == second
    assert {"objects", "byType", "byName",
            "links", "validation"}.issubset(first)
    assert "location.toll_gate_17_black" in first["objects"]
    assert "location.toll_gate_17_black" in first["byType"]["location"]
    assert first["byName"]["Toll Gate 17-Black"] == ["location.toll_gate_17_black"]
    assert first["objects"]["location.toll_gate_17_black"]["relationships"]["regionId"] == "region.redmarket"
    assert first["links"]["outboundByObject"]["location.toll_gate_17_black"]
    assert first["links"]["unresolved"] == []
    assert first["validation"]["ok"] is True
