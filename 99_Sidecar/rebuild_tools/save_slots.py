"""Campaign save slots session resume."""
import json
from pathlib import Path
from campaign_persistence import save, load
from models import CampaignState

ROOT = Path(__file__).resolve().parent.parent / "saves"

def save_slot(name, state):
    ROOT.mkdir(exist_ok=True)
    return save(state, ROOT / f"{name}.json")

def load_slot(name):
    return load(ROOT / f"{name}.json")

def list_slots():
    return sorted(p.stem for p in ROOT.glob("*.json")) if ROOT.exists() else []
