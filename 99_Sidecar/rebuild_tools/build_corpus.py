"""GUARD: rerun overwrites manual corpus edits. Dry run and diff required, orchestrator approval before apply. Retirement recommended, intake_batch.py successor.

Assemble received Vantarum rule examples into a clean corpus.

Reads uploaded example files with python-frontmatter, routes each by its
type field into corpus/01_Rules/<Folder>/, and names files from the stable
id. Source files are copied verbatim. Nothing is rewritten.
"""

import re
import shutil
from pathlib import Path

import frontmatter

ROOT = Path(__file__).resolve().parent.parent
UPLOADS = ROOT.parent / "user" / "files"
CORPUS = ROOT / "corpus"

FOLDERS = {
    "ability": "01_Rules/Abilities",
    "attribute": "01_Rules/Attributes",
    "resource": "01_Rules/Resources",
    "skill": "01_Rules/Skills",
    "trigger": "01_Rules/Triggers",
    "region": "02_World/Regions",
    "realm": "02_World",
    "location": "02_World/Locations",
    "faction": "03_Factions",
    "item": "01_Rules/Items",
    "trait": "05_Player/Traits",
    "npc": "04_NPCs",
}

ID_RE = re.compile(r"^id: (ability|attribute|resource|skill|trigger|region|realm|location|faction|item|trait|npc)\.", re.M)

# IDs renamed on 2026-12-25, see alias-map-21.md. Uploads still carry old
# names, so skip them rather than resurrecting pre-rename corpus files.
RENAMED_OLD_IDS = {
    "faction.null_cartel", "location.null_exchange", "region.echo_helix_spire",
    "faction.chrome_sepulcher", "faction.velvet_circuit", "faction.ledger_guild",
    "faction.spire_regents", "location.helix_research_platform",
    "location.falling_spiral_hab", "location.sepulcher_vault",
    "location.regent_lift_terminus", "ability.mind_bulwark",
    "ability.iron_nerve", "ability.rumor_weave",
}


def main():
    placed = []
    for path in sorted(UPLOADS.glob("*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        if not ID_RE.search(text):
            continue
        post = frontmatter.loads(text)
        kind = post.get("type")
        oid = post.get("id")
        if kind not in FOLDERS or not oid:
            print(f"skip {path.name}: type={kind} id={oid}")
            continue
        if oid in RENAMED_OLD_IDS:
            print(f"skip renamed {oid}: corpus copy carries new name and alias")
            continue
        slug = oid.split(".", 1)[1]
        dest_dir = CORPUS / FOLDERS[kind]
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / f"{slug}.md"
        shutil.copyfile(path, dest)
        placed.append((kind, oid, dest.relative_to(ROOT)))
    counts = {}
    for kind, _, _ in placed:
        counts[kind] = counts.get(kind, 0) + 1
    print(f"Placed {len(placed)} files: {counts}")
    for kind, oid, rel in placed:
        print(f"  {oid} -> {rel}")


if __name__ == "__main__":
    main()
