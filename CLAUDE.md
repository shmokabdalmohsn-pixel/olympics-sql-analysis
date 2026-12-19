# CLAUDE.md

Guidance for AI coding assistants. See [ARCHITECTURE.md](ARCHITECTURE.md).

## Rules

- One question per file in `sql/`, named `NN_short_name.sql`; the first line is `-- QN: <question>`.
- Queries are `SELECT` only and must run on SQLite.
- Be explicit about "medal records" (per athlete) vs "medals awarded" (team medal counted once).
- After changing a query, run `python scripts/run_analysis.py` and commit the updated `results/` and `charts/`.
- If a headline number in the README changes, update `tests/test_queries.py` and the README together.
- Conventional Commits: `feat:` new query, `fix:` query correction, `docs:`, `test:`, `ci:`.

## Commands

```bash
python scripts/build_db.py && python scripts/run_analysis.py && pytest
```
