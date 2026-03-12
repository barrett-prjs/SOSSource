"""Standalone data loader for source build. Loads from base_data folder next to this file."""
from __future__ import annotations

import json
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
BASE_DATA_DIR = _SCRIPT_DIR / "base_data"


def _load_json(path: Path, default: dict):
    if not path.exists():
        return default.copy()
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_country_records():
    path = BASE_DATA_DIR / "countries.json"
    return _load_json(path, {})


def get_region_payload():
    return {
        "regions": _load_json(BASE_DATA_DIR / "regions.json", {}),
        "cities": _load_json(BASE_DATA_DIR / "cities.json", {}),
        "world_regions": _load_json(BASE_DATA_DIR / "world_regions.json", {}),
        "biomes": _load_json(BASE_DATA_DIR / "biomes.json", {}),
    }
