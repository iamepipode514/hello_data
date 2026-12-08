from pathlib import Path

import pytest

from hello_data.summary import summarize_column


def write_csv(tmp_path: Path, text: str) -> Path:
    p = tmp_path / "sample.csv"
    p.write_text(text)
    return p


def test_summarize_column(tmp_path: Path) -> None:
    p = write_csv(tmp_path, "name,price\na,10\nb,\nc,30\n")
    assert summarize_column(p, "price") == {"count": 2, "min": 10.0, "max": 30.0, "mean": 20.0}


def test_summarize_column_empty(tmp_path: Path) -> None:
    p = write_csv(tmp_path, "name,price\na,\n")
    with pytest.raises(ValueError):
        summarize_column(p, "price")
