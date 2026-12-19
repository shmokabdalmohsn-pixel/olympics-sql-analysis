# Security

- **No secrets:** the project needs no credentials. `.env` files are git-ignored.
- **Data source:** CSVs are downloaded over HTTPS from a fixed URL in `scripts/build_db.py`, and inserted with parameterised `executemany` (no string-built SQL).
- **Read-only analysis:** the queries in `sql/` only use `SELECT`; the database is rebuilt from scratch on every run.
- **Personal data:** the dataset contains public historical sports results only.
- **CI:** GitHub Actions runs with read-only `contents` permission and official actions only.

Questions: **shmokabdalmohsn@gmail.com**
