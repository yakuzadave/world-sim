"""Wire the world layer: draft routes and Gravewater Sump locations.

Muse authored drafts, origin claude_draft, status draft, bespoke only.
Routes connect authored locations with owner, toll, hazard, and clock.
Distance is Manhattan distance between authored coordinates.
"""

from pathlib import Path

import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus" / "02_World"

ROUTES = [
    ("ash_road", "Ash Road", "location.bone_filter_fields", "location.shardwind_gate",
     "faction.bone_dust_reclaimers", "filter canister or water share",
     "shardwind exposure, clogging masks", "resource.toxicity"),
    ("checkpoint_salvage_road", "Checkpoint Salvage Road", "location.shardwind_gate", "location.union_boltroom",
     "faction.municipal_enclosure", "name declared at the gatehouse",
     "contraband inspection, false name recognition", "resource.heat"),
    ("bolt_store_alley", "Bolt Store Alley", "location.union_boltroom", "location.furnace_nine",
     "faction.free_coil_union", "a favor owed to the shift crew",
     "quota sirens, combine patrol timing", "resource.heat"),
    ("heat_contract_road", "Heat Contract Road", "location.furnace_nine", "location.red_ledger_countinghouse",
     "faction.helix_furnace_combine", "scrip toll at the contract checkpoint",
     "witnesses, debt inspection", "resource.heat"),
    ("ledger_lane", "Ledger Lane", "location.red_ledger_countinghouse", "location.null_exchange",
     "faction.ledger_guild", "receipt shown or name surrendered",
     "record brokers, rumor witnesses", "resource.heat"),
    ("debt_climb", "Debt Climb", "location.red_ledger_countinghouse", "location.sepulcher_vault",
     "faction.spire_regents", "altitude permit or clinic credit",
     "breath allowance checks, armed valets", "resource.heat"),
    ("vault_promenade", "Vault Promenade", "location.sepulcher_vault", "location.regent_lift_terminus",
     "faction.chrome_sepulcher", "devotional accounting, a confession on file",
     "silent orderlies, seal readers", "resource.heat"),
    ("service_corridors", "Service Corridors", "location.regent_lift_terminus", "location.helix_research_platform",
     "faction.velvet_circuit", "route fee in favors, never scrip",
     "brownouts, recorded voices", "resource.focus"),
    ("hab_stairs", "Hab Stairs", "location.helix_research_platform", "location.falling_spiral_hab",
     "faction.spire_regents", "eviction seal respected or bribed past",
     "structural groan, angry tenants", "resource.morale"),
    ("sluice_stairs", "Sluice Stairs", "location.furnace_nine", "location.mournlight_ferry",
     "faction.gravewater_kin", "ferry scrip or salvage share",
     "black canal water, bad air bloom risk", "resource.toxicity"),
    ("bone_dock_run", "Bone Dock Run", "location.mournlight_ferry", "location.bone_filter_fields",
     "faction.gravewater_kin", "bone tags surrendered for inspection",
     "poisoned salvage, ash shore", "resource.toxicity"),
    ("drainage_tunnels", "Drainage Tunnels", "location.null_exchange", "location.mournlight_ferry",
     "faction.null_cartel", "medicine, fugitive, or body carried without questions",
     "flooded sections, cartel toll collectors", "resource.toxicity"),
]

COORDS = {
    "location.bone_filter_fields": (-4, -2),
    "location.shardwind_gate": (-3, -1),
    "location.union_boltroom": (-2, 0),
    "location.furnace_nine": (-1, 0),
    "location.red_ledger_countinghouse": (1, -1),
    "location.null_exchange": (2, -2),
    "location.sepulcher_vault": (1, 2),
    "location.regent_lift_terminus": (0, 3),
    "location.helix_research_platform": (2, 4),
    "location.falling_spiral_hab": (3, 3),
    "location.mournlight_ferry": (-2, -2),
    "location.sluice_shrine": (-1, -3),
}

SUMP_LOCATIONS = [
    {
        "id": "location.mournlight_ferry",
        "name": "Mournlight Ferry",
        "x": -2, "y": -2, "radius": 10,
        "basicInfo": "A lantern lit ferry dock where Gravewater Kin pole black canal barges between bone docks, sluice stairs, and drowned transit arteries.",
        "factions": ["[[Gravewater Kin]]", "[[Null Cartel]]"],
        "factionIds": ["faction.gravewater_kin", "faction.null_cartel"],
        "visualTags": ["mournlight lanterns", "bone dock planks", "black canal water", "ferry toll bell"],
        "hiddenInfo": "The ferry toll bell rings itself when the managed sump level drops, warning the Kin before any gauge moves.",
        "pressures": ["Ferry toll dispute", "Rising black water", "Cartel cargo inspection", "Something surfaces near the dock"],
    },
    {
        "id": "location.sluice_shrine",
        "name": "Sluice Shrine",
        "x": -1, "y": -3, "radius": 8,
        "basicInfo": "An illegal shrine built into a rusted sluice gate, where sump workers leave filter offerings and confess debts to the water.",
        "factions": ["[[Gravewater Kin]]", "[[Free Coil Union]]"],
        "factionIds": ["faction.gravewater_kin", "faction.free_coil_union"],
        "visualTags": ["filter offerings", "rusted sluice gate", "candle stubs in jars", "wet confession slips"],
        "hiddenInfo": "Confession slips left at the shrine are collected weekly by someone paying Gravewater Kin in clinic credit.",
        "pressures": ["Shrine keeper demands an offering", "Sluice gate groans under pressure", "Union organizer recruits openly", "Confession slip recognized"],
    },
]


def write_route(spec):
    slug, name, src, dst, owner, toll, hazard, clock = spec
    (x1, y1), (x2, y2) = COORDS[src], COORDS[dst]
    distance = abs(x1 - x2) + abs(y1 - y2)
    body = (
        f"{name} connects {src} to {dst}. Distance {distance} by authored coordinates. "
        f"Owner {owner} collects the toll: {toll}. Hazard: {hazard}. "
        f"Pressure lands on {clock} when the route goes wrong."
    )
    post = frontmatter.Post(body)
    post.metadata = {
        "id": f"route.{slug}",
        "type": "route",
        "name": name,
        "status": "draft",
        "known": True,
        "origin": "claude_draft",
        "fromId": src,
        "toId": dst,
        "distance": distance,
        "ownerId": owner,
        "toll": toll,
        "hazard": hazard,
        "pressureClock": clock,
        "export": {"voyage": False, "bespoke": True},
        "tags": ["vantarum/route"],
    }
    dest_dir = CORPUS / "Routes"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{slug}.md"
    dest.write_text(frontmatter.dumps(post) + "\n", encoding="utf-8")
    return dest


def write_location(spec):
    pressures = "\n".join(f"- {p}" for p in spec["pressures"])
    body = (
        f"{spec['basicInfo']}\n\n## Scene Pressures\n\n{pressures}\n\n"
        f"## Hidden Info\n\n> [!secret]\n> {spec['hiddenInfo']}"
    )
    post = frontmatter.Post(body)
    post.metadata = {
        "id": spec["id"],
        "type": "location",
        "name": spec["name"],
        "status": "draft",
        "known": True,
        "origin": "claude_draft",
        "basicInfo": spec["basicInfo"],
        "x": spec["x"],
        "y": spec["y"],
        "radius": spec["radius"],
        "region": "[[Gravewater Sump]]",
        "regionId": "region.gravewater_sump",
        "complexityType": "complex",
        "detailType": "detailed",
        "areas": {},
        "factions": spec["factions"],
        "factionIds": spec["factionIds"],
        "visualTags": spec["visualTags"],
        "hiddenInfo": spec["hiddenInfo"],
        "export": {"voyage": False, "bespoke": True},
        "tags": ["vantarum/location"],
    }
    dest = CORPUS / "Locations" / f"{spec['id'].split('.', 1)[1]}.md"
    dest.write_text(frontmatter.dumps(post) + "\n", encoding="utf-8")
    return dest


def main():
    for spec in SUMP_LOCATIONS:
        print("drafted", write_location(spec).relative_to(ROOT))
    for spec in ROUTES:
        print("drafted", write_route(spec).relative_to(ROOT))


if __name__ == "__main__":
    main()
