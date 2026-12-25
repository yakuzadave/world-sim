"""Campaign persistence save load Pydantic state."""
import json
from pathlib import Path
from models import CampaignState

def save(state, path):
    model = CampaignState(**state) if isinstance(state, dict) else state
    Path(path).write_text(model.model_dump_json(indent=2))
    return model

def load(path):
    return CampaignState(**json.loads(Path(path).read_text()))
