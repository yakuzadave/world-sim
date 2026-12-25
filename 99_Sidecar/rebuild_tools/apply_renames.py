"""Apply the 2026-12-25 naming migration to the corpus.

Renames display names and stable IDs, records old IDs as aliases and old
names as formerName on renamed objects, renames files, and rewrites every
reference in corpus frontmatter and bodies.
"""

from pathlib import Path

import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

# old_id, new_id, old_name, new_name
RENAMES = [
    ("faction.null_cartel", "faction.the_unsigned", "Null Cartel", "The Unsigned"),
    ("location.null_exchange", "location.the_cold_safe", "Null Exchange", "The Cold Safe"),
    ("region.echo_helix_spire", "region.brownout_spire", "Echo Helix Spire", "Brownout Spire"),
    ("faction.chrome_sepulcher", "faction.sepulcher_of_recovered_hands", "Chrome Sepulcher", "Sepulcher of Recovered Hands"),
    ("faction.velvet_circuit", "faction.the_black_switch", "Velvet Circuit", "The Black Switch"),
    ("faction.ledger_guild", "faction.guild_of_stamped_mercy", "Ledger Guild", "Guild of Stamped Mercy"),
    ("faction.spire_regents", "faction.white_tile_houses", "Spire Regents", "The White Tile Houses"),
    ("location.helix_research_platform", "location.succession_archive_platform", "Helix Research Platform", "Succession Archive Platform"),
    ("location.falling_spiral_hab", "location.hollow_support_hab", "Falling Spiral Hab", "Hollow Support Hab"),
    ("location.sepulcher_vault", "location.implant_reliquary_vault", "Sepulcher Vault", "Implant Reliquary Vault"),
    ("location.regent_lift_terminus", "location.altitude_seal_terminus", "Regent Lift Terminus", "Altitude Seal Terminus"),
    ("ability.mind_bulwark", "ability.hold_your_name", "Mind Bulwark", "Hold Your Name"),
    ("ability.iron_nerve", "ability.stand_for_the_bell", "Iron Nerve", "Stand for the Bell"),
    ("ability.rumor_weave", "ability.seed_the_market_lie", "Rumor Weave", "Seed the Market Lie"),
    ("npc.no_face_kel", "npc.kel_the_unsigned", "No-Face Kel", "Kel the Unsigned"),
    ("npc.prior_chrome", "npc.prior_of_the_cold_incense", "Prior Chrome", "Prior of the Cold Incense"),
    ("faction.helix_ascendants", "faction.second_voices", "Helix Ascendants", "The Second Voices"),
]


def main():
    by_old_id = {r[0]: r for r in RENAMES}
    changed = 0
    renamed_files = []
    for path in sorted(CORPUS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        original = text
        lines = text.splitlines(keepends=True)
        for i, line in enumerate(lines):
            if line.startswith("formerName:") or line.strip().startswith("- ") and any(r[0] in line for r in RENAMES) and "aliases" in "".join(lines[max(0,i-3):i]):
                continue
            for old_id, new_id, old_name, new_name in RENAMES:
                line = line.replace(old_id, new_id)
                line = line.replace(old_name, new_name)
            lines[i] = line
        text = "".join(lines)
        post = frontmatter.loads(text)
        oid = post.get("id")
        # The id in text was already replaced, so detect renamed objects by new id.
        match = [r for r in RENAMES if r[1] == oid]
        if match:
            old_id, new_id, old_name, new_name = match[0]
            aliases = post.get("aliases") or []
            if old_id not in aliases:
                aliases.append(old_id)
            post["aliases"] = aliases
            post["formerName"] = old_name
            text = frontmatter.dumps(post) + "\n"
        if text != original:
            path.write_text(text, encoding="utf-8")
            changed += 1
        if match:
            slug = oid.split(".", 1)[1]
            dest = path.parent / f"{slug}.md"
            if dest != path:
                path.rename(dest)
                renamed_files.append((path.name, dest.name))
    print(f"Files changed: {changed}")
    for old, new in renamed_files:
        print(f"  {old} -> {new}")


if __name__ == "__main__":
    main()
