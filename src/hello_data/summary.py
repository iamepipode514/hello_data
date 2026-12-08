"""Summarise a numeric column of a CSV file."""

import csv
from pathlib import Path
from statistics import mean


def summarize_column(path: Path, column: str) -> dict[str, float]:
    """Return count, min, max and mean of a numeric column. Empty cells are skipped."""
    with path.open(newline="") as f:
        values = [float(row[column]) for row in csv.DictReader(f) if row[column].strip()]
    if not values:
        raise ValueError(f"No numeric values in column '{column}'.")
    return {"count": len(values), "min": min(values), "max": max(values), "mean": mean(values)}
