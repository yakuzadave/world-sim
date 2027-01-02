"""Create corpus object from template through Templater Python."""
import argparse, json, re
from pathlib import Path
from templater_py import TemplaterPy

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "corpus/08_Templates"
DESTINATIONS = {
    "faction": "corpus/03_Factions", "npc": "corpus/04_NPCs",
    "location": "corpus/02_World/Locations", "region": "corpus/02_World/Regions",
    "route": "corpus/02_World/Routes", "quest": "corpus/06_Campaigns/Quests",
    "item": "corpus/05_Player/Items", "trait": "corpus/05_Player/Traits",
    "ability": "corpus/01_Rules/Abilities", "skill": "corpus/01_Rules/Skills",
    "trigger": "corpus/01_Rules/Triggers", "table": "corpus/02_World/Tables",
}

def slugify(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")

def create(kind, name, dry_run=False, variables=None):
    template = TEMPLATES / f"{kind.title()}.md"
    if not template.exists():
        raise FileNotFoundError(f"template missing: {template.name}")
    slug = slugify(name)
    dest_dir = ROOT / DESTINATIONS.get(kind, "corpus")
    dest = dest_dir / f"{slug}.md"
    if dest.exists():
        raise FileExistsError(f"object exists: {dest}")
    vars_ = dict(variables or {})
    vars_["status"] = "draft"
    text = TemplaterPy(title=name, variables=vars_, template_path=template).render(template.read_text())
    if not dry_run:
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
    return {"id": f"{kind}.{slug}", "path": str(dest.relative_to(ROOT)),
            "dryRun": dry_run, "preview": text[:400]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind"); ap.add_argument("name")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    print(json.dumps(create(args.kind, args.name, args.dry_run), indent=2))

if __name__ == "__main__":
    main()
