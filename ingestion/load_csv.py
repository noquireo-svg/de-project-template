"""Load a sample matches CSV into Postgres."""

from pathlib import Path

from ingestion.db import get_connection

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS matches (
    match_id   INTEGER PRIMARY KEY,
    home_team  TEXT NOT NULL,
    away_team  TEXT NOT NULL,
    home_goals INTEGER NOT NULL,
    away_goals INTEGER NOT NULL
)
"""

COPY_SQL = "COPY matches FROM STDIN WITH (FORMAT csv, HEADER true)"


def load_matches(csv_path: Path) -> int:
    """Replace the contents of `matches` with the CSV and return the row count."""
    with get_connection() as conn:
        conn.execute(CREATE_TABLE)
        conn.execute("TRUNCATE matches")
        with conn.cursor() as cur, cur.copy(COPY_SQL) as copy:
            with csv_path.open() as f:
                while chunk := f.read(8192):
                    copy.write(chunk)
        row = conn.execute("SELECT count(*) FROM matches").fetchone()
    return int(row[0]) if row else 0


if __name__ == "__main__":
    count = load_matches(Path("data/sample_matches.csv"))
    print(f"Loaded {count} rows into matches")
