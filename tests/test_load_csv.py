from pathlib import Path

from ingestion.load_csv import load_matches


def test_load_matches_returns_row_count() -> None:
    assert load_matches(Path("data/sample_matches.csv")) == 3
