"""Download the Olympic history dataset and load it into a SQLite database.

Usage:
    python scripts/build_db.py

Creates data/olympics.db with two tables:
    athlete_events  one row per athlete per event (271,116 rows, 1896-2016)
    noc_regions     maps each NOC code to a region name
"""

from __future__ import annotations

import csv
import io
import sqlite3
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DB_PATH = DATA_DIR / "olympics.db"

SOURCE = "https://raw.githubusercontent.com/rgriff23/Olympic_history/master/data/"
FILES = ["athlete_events.csv", "noc_regions.csv"]

SCHEMA = """
DROP TABLE IF EXISTS athlete_events;
DROP TABLE IF EXISTS noc_regions;

CREATE TABLE athlete_events (
    id      INTEGER NOT NULL,   -- athlete id (one athlete appears in many rows)
    name    TEXT    NOT NULL,
    sex     TEXT    NOT NULL CHECK (sex IN ('M', 'F')),
    age     INTEGER,
    height  REAL,
    weight  REAL,
    team    TEXT,
    noc     TEXT    NOT NULL,   -- National Olympic Committee code
    games   TEXT    NOT NULL,   -- e.g. '2016 Summer'
    year    INTEGER NOT NULL,
    season  TEXT    NOT NULL CHECK (season IN ('Summer', 'Winter')),
    city    TEXT,
    sport   TEXT    NOT NULL,
    event   TEXT    NOT NULL,
    medal   TEXT    CHECK (medal IN ('Gold', 'Silver', 'Bronze'))  -- NULL = no medal
);

CREATE TABLE noc_regions (
    noc    TEXT PRIMARY KEY,
    region TEXT,
    notes  TEXT
);

CREATE INDEX idx_events_medal  ON athlete_events (medal);
CREATE INDEX idx_events_noc    ON athlete_events (noc);
CREATE INDEX idx_events_year   ON athlete_events (year, season);
"""


def download(name: str) -> Path:
    """Download a source file once and reuse it on later runs."""
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / name
    if not path.exists():
        print(f"Downloading {name} ...")
        urllib.request.urlretrieve(SOURCE + name, path)
    return path


def clean(value: str) -> str | None:
    """The source uses the text 'NA' for missing values."""
    return None if value in ("NA", "") else value


def to_number(value: str, kind: type) -> float | int | None:
    value = clean(value)
    return None if value is None else kind(float(value))


def build() -> Path:
    events_csv = download("athlete_events.csv")
    regions_csv = download("noc_regions.csv")

    if DB_PATH.exists():
        DB_PATH.unlink()
    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)

    with events_csv.open(newline="", encoding="utf-8") as f:
        rows = (
            (
                int(r["ID"]), r["Name"], r["Sex"],
                to_number(r["Age"], int), to_number(r["Height"], float), to_number(r["Weight"], float),
                r["Team"], r["NOC"], r["Games"], int(r["Year"]), r["Season"], r["City"],
                r["Sport"], r["Event"], clean(r["Medal"]),
            )
            for r in csv.DictReader(f)
        )
        con.executemany(
            "INSERT INTO athlete_events VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", rows
        )

    # This file uses old Mac line endings (\r), so normalise them first.
    text = regions_csv.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    regions = [
        (r["NOC"], clean(r["region"]), clean(r["notes"]))
        for r in csv.DictReader(io.StringIO(text))
    ]
    con.executemany("INSERT INTO noc_regions VALUES (?,?,?)", regions)

    con.commit()
    total = con.execute("SELECT COUNT(*) FROM athlete_events").fetchone()[0]
    medals = con.execute("SELECT COUNT(*) FROM athlete_events WHERE medal IS NOT NULL").fetchone()[0]
    con.close()
    print(f"Built {DB_PATH.relative_to(ROOT)}: {total:,} rows, {medals:,} medal records")
    return DB_PATH


if __name__ == "__main__":
    build()
