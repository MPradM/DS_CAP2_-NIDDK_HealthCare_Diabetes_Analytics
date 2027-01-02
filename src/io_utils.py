"""I/O helpers and path resolution for DS_CAP2."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd


def get_project_root() -> Path:
    """Return the repository root directory (parent of src/)."""
    return Path(__file__).resolve().parent.parent


def read_csv_checked(path: str | Path, **kwargs: Any) -> pd.DataFrame:
    """Read a CSV file after verifying it exists."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Required CSV not found: {csv_path}")
    return pd.read_csv(csv_path, **kwargs)


def write_json(path: str | Path, payload: dict[str, Any]) -> Path:
    """Write a JSON manifest with UTF-8 encoding and clean formatting."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out_path