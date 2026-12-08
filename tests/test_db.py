from ingestion.db import get_connection


def test_postgres_connection() -> None:
    with get_connection() as conn:
        row = conn.execute("SELECT 1").fetchone()
    assert row == (1,)
