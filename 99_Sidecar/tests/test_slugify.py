from vantarum_sidecar.import_voyage import slugify, stable_id


def test_slugify_examples() -> None:
    assert slugify("Toll Gate 17-Black") == "toll_gate_17_black"
    assert slugify("Saint Cinder's Vaults") == "saint_cinders_vaults"
    assert slugify("weapon_skill") == "weapon_skill"
    assert slugify("Suppressing Fire") == "suppressing_fire"


def test_stable_id_avoids_duplicates() -> None:
    used = {"faction.helix_furnace_combine"}
    assert stable_id("faction", "Helix Furnace Combine",
                     used) == "faction.helix_furnace_combine_2"
