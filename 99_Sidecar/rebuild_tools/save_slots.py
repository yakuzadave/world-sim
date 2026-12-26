"""Campaign save slots session resume and lifecycle."""
import re
import shutil
from pathlib import Path
from campaign_persistence import save, load
from models import CampaignState

ROOT = Path(__file__).resolve().parent.parent / "saves"
NAME_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")


def valid_slot_name(name):
    return bool(NAME_PATTERN.match(name or ""))


def slot_path(name, root=None):
    if not valid_slot_name(name):
        raise ValueError(f"invalid slot name: {name!r}")
    base = Path(root) if root is not None else ROOT
    return base / f"{name}.json"


def save_slot(name, state, root=None):
    path = slot_path(name, root=root)
    path.parent.mkdir(parents=True, exist_ok=True)
    return save(state, path)


def load_slot(name, root=None):
    return load(slot_path(name, root=root))


def list_slots(root=None):
    base = Path(root) if root is not None else ROOT
    return sorted(p.stem for p in base.glob("*.json")) if base.exists() else []


def _source_and_target(source, target, root):
    if source == target:
        raise ValueError("source and target slot names must differ")
    source_path = slot_path(source, root=root)
    target_path = slot_path(target, root=root)
    if not source_path.exists():
        raise FileNotFoundError(f"no save slot named {source}")
    if target_path.exists():
        raise FileExistsError(f"save slot already exists: {target}")
    return source_path, target_path


def rename_slot(source, target, root=None):
    source_path, target_path = _source_and_target(source, target, root)
    source_path.replace(target_path)
    return target_path


def copy_slot(source, target, root=None):
    source_path, target_path = _source_and_target(source, target, root)
    shutil.copy2(source_path, target_path)
    return target_path


def delete_slot(name, root=None):
    path = slot_path(name, root=root)
    if not path.exists():
        raise FileNotFoundError(f"no save slot named {name}")
    path.unlink()
    return path
