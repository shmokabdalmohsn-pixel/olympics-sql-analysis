"""Sanity checks: every query runs, and the key findings in the README stay true."""

import sqlite3
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "olympics.db"
SQL_DIR = ROOT / "sql"


@pytest.fixture(scope="module")
def con():
    if not DB_PATH.exists():
        pytest.skip("Run scripts/build_db.py first")
    connection = sqlite3.connect(DB_PATH)
    yield connection
    connection.close()


def query(con, name: str) -> pd.DataFrame:
    return pd.read_sql_query((SQL_DIR / f"{name}.sql").read_text(encoding="utf-8"), con)


@pytest.mark.parametrize("sql_file", sorted(SQL_DIR.glob("*.sql")), ids=lambda p: p.stem)
def test_every_query_runs_and_returns_rows(con, sql_file):
    df = pd.read_sql_query(sql_file.read_text(encoding="utf-8"), con)
    assert not df.empty


def test_dataset_size(con):
    total, medals = con.execute(
        "SELECT COUNT(*), COUNT(medal) FROM athlete_events"
    ).fetchone()
    assert total == 271_116
    assert medals == 39_783


def test_summer_has_most_medals(con):
    df = query(con, "02_summer_vs_winter").set_index("season")
    assert df.loc["Summer", "medal_records"] == 34_088
    assert df.loc["Winter", "medal_records"] == 5_695
    # De-duplicated team medals must always be fewer than individual records.
    assert (df["medals_awarded"] < df["medal_records"]).all()


def test_usa_leads_silver(con):
    df = query(con, "03_top_silver_countries")
    assert list(df["noc"][:3]) == ["USA", "GBR", "URS"]
    assert df.iloc[0]["silver_medals"] == 1_641


def test_female_share_grows(con):
    df = query(con, "06_female_participation_trend")
    assert df.iloc[0]["female_pct"] == 0          # 1896: no women
    assert df.iloc[-1]["female_pct"] > 40         # 2016: 45%


def test_most_decorated_is_phelps(con):
    df = query(con, "07_most_decorated_athletes")
    assert df.iloc[0]["name"].startswith("Michael Fred Phelps")
    assert df.iloc[0]["total_medals"] == 28
