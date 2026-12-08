"""Load settings from .env. The only place that reads secrets."""

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"

load_dotenv(PROJECT_ROOT / ".env")


def get_secret(name: str, required: bool = True) -> str | None:
    """Return an env value. Raise if required and missing. Never log the value."""
    value = os.getenv(name)
    if required and not value:
        raise RuntimeError(f"Missing {name}. Add it to .env (see .env.example).")
    return value
