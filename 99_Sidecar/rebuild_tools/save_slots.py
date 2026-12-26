"""Campaign save slots session resume."""
import re
from pathlib import Path
from campaign_persistence import save, load
from models import CampaignState

ROOT = Path(__file__).resolve().parent.parent / "saves"
NAME_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")


def valid_slot_name(name):
    return bool(NAME_PATTERN.match(name or ""))


def slot_path(name):
    if not valid_slot_name(name):
        raise ValueError(f"invalid slot name: {name!r}")
    return ROOT / f"{name}.json"


def save_slot(name, state):
    ROOT.mkdir(exist_ok=True)
    return save(state, slot_path(name))


def load_slot(name):
    return load(slot_path(name))


def list_slots():
    return sorted(p.stem for p in ROOT.glob("*.json")) if ROOT.exists() else []
