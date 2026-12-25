"""Stage vault mapped snapshot and push to yakuzadave/world-sim main."""
import shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGE = ROOT.parent / "vantarum-push"
PATHS = Path("/tmp/vantarum-paths.txt")

def stage():
    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True)
    for folder in ["01_Rules", "02_World", "03_Factions", "05_Player", "06_Campaigns", "08_Templates"]:
        src = ROOT / "corpus" / folder
        if src.exists():
            shutil.copytree(src, STAGE / folder)
    (STAGE / "04_Characters").mkdir()
    shutil.copytree(ROOT / "corpus/04_NPCs", STAGE / "04_Characters/NPCs")
    rebuild = STAGE / "00_System/Rebuild"; rebuild.mkdir(parents=True)
    for p in list(ROOT.glob("*.md")) + list(ROOT.glob("*.canvas")):
        shutil.copy(p, rebuild / p.name)
    shutil.copy(ROOT / "AGENTS.md", STAGE / "AGENTS.md")
    merge = STAGE / "99_Sidecar/sidecar_merge"; merge.mkdir(parents=True)
    (merge / "README.md").write_text("Runtime modules merge map: models, story_router, prompt_chain, campaign_persistence into vantarum_sidecar package. Rebuild tools remain entry points.")
    tools = STAGE / "99_Sidecar/rebuild_tools"; tools.mkdir(parents=True)
    for p in list((ROOT / "tools").glob("*.py")) + [ROOT / "tools/requirements.txt"]:
        if p.exists():
            shutil.copy(p, tools / p.name)
    files = [str(p.relative_to(STAGE)) for p in STAGE.rglob("*") if p.is_file()]
    PATHS.write_bytes(b"\0".join(f.encode() for f in files) + b"\0")
    return len(files)

def main():
    message = sys.argv[1] if len(sys.argv) > 1 else "Vantarum increment"
    count = stage()
    print(f"staged {count} files")
    result = subprocess.run(
        ["/opt/hatch/bin/github", "push-files", "--owner", "yakuzadave",
         "--repo", "world-sim", "--branch", "main", "--message", message,
         "--source-dir", str(STAGE), "--paths-file", str(PATHS)],
        capture_output=True, text=True)
    print(result.stdout); print(result.stderr, file=sys.stderr)
    raise SystemExit(result.returncode)

if __name__ == "__main__":
    main()
