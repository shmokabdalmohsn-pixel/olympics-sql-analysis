# Architecture

## Purpose

A reproducible SQL analysis of the Olympic history dataset: anyone can rebuild the database, re-run every query and get the same tables and charts.

## Pipeline

```
CSV files (GitHub mirror of the Kaggle dataset)
   │  scripts/build_db.py: download once, clean 'NA' values, typed schema, indexes
   ▼
data/olympics.db (SQLite)
   │  scripts/run_analysis.py: runs sql/*.sql in order with pandas
   ▼
results/*.csv + results/RESULTS.md      charts/*.png
   │
   ▼  tests/test_queries.py: every query runs, key findings still hold
```

## Data Model

- `athlete_events`: one row per athlete per event. `medal` is `NULL` when no medal was won. Indexed on `medal`, `noc`, `(year, season)`.
- `noc_regions`: NOC code → region name (the primary key is `noc`).

## Design Decisions

- **SQLite:** no server to install, and the same file opens in DB Browser for SQLite.
- **One question per `.sql` file:** the first comment line is the question, and it becomes the heading in RESULTS.md.
- **Generated data is not committed:** the 41 MB CSV and the database are git-ignored; results and charts are committed so they show on GitHub.
- **Tests pin the headline numbers,** so a wrong query change is caught in CI.
