import json
from pathlib import Path

CONFIG_PATH = Path("configs/pipeline_config.json")

def load_config() -> dict:
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"Missing config file: {CONFIG_PATH}")
    return json.loads(CONFIG_PATH.read_text())
