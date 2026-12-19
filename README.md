# 🏅 Olympics SQL Analysis

![CI](https://github.com/shmokabdalmohsn-pixel/olympics-sql-analysis/actions/workflows/ci.yml/badge.svg)
![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

An SQL analysis of **120 years of Olympic history (1896–2016)**: **271,116** athlete-event records, including **39,783** medal records. It answers 8 questions using `GROUP BY`, `HAVING`, `JOIN`, CTEs, conditional aggregation and window functions.

> This started as a team database project in DB Browser for SQLite. I rebuilt it as a reproducible pipeline: one command builds the database, runs every query and redraws the charts, and automated tests check that the findings stay correct.

## 📊 Key Findings

**1. Summer Games dominate.** The Summer Games hold **86%** of all medal records (34,088 vs 5,695), because they have many more sports and events.

![Summer vs Winter](charts/summer_vs_winter.png)

**2. The USA leads by a wide margin.** Counting each team medal once, the USA has **1,131 golds and 2,823 medals in total**. It also leads silver medal records (1,641), ahead of Great Britain (739) and the Soviet Union (732).

![Top countries](charts/top_countries.png)

**3. Women's participation grew from 0% to 45%.** Women made up **0%** of Summer athletes in 1896 and **45%** in 2016. The biggest growth came after 1972.

![Female participation](charts/female_participation.png)

**4. Women won 44% of the medals in Sochi 2014:** 265 medal records (91 gold) across 14 sports.

**5. Michael Phelps** is the most decorated Olympian in the data, with **28 medals (23 gold)**.

**6. Saudi Arabia** won its first Olympic medals in **Sydney 2000** (a silver in the 400 m hurdles and an individual bronze in show jumping) and a team bronze in show jumping in **London 2012**.

All query outputs: [results/RESULTS.md](results/RESULTS.md)

## ❓ Questions and Queries

| # | Question | SQL techniques | Query |
|---|---|---|---|
| 1 | Who won medals at 3+ different Games? | `GROUP BY`, `COUNT(DISTINCT)`, `HAVING` | [01](sql/01_multi_year_medalists.sql) |
| 2 | Summer vs Winter medals | Window function `SUM() OVER ()` | [02](sql/02_summer_vs_winter.sql) |
| 3 | Top 5 countries by silver medals | `LEFT JOIN`, `COALESCE` | [03](sql/03_top_silver_countries.sql) |
| 4 | Women's results at Sochi 2014 | `SUM(CASE …)`, subquery | [04](sql/04_women_medals_2014.sql) |
| 5 | Top 10 regions by medals awarded | CTE, `SELECT DISTINCT` de-duplication | [05](sql/05_top_countries_medals_awarded.sql) |
| 6 | Female participation over time | `COUNT(DISTINCT CASE …)` | [06](sql/06_female_participation_trend.sql) |
| 7 | Most decorated athletes | `RANK() OVER` | [07](sql/07_most_decorated_athletes.sql) |
| 8 | Saudi Arabia at the Olympics | Two CTEs, `GROUP_CONCAT` | [08](sql/08_saudi_arabia.sql) |

### ⚠️ "Medal records" vs "medals awarded"

The dataset has one row per **athlete**. So a basketball team's gold appears 12 times. Queries 1 to 4 and 7 count **records**, which is right for questions about athletes. Queries 2, 5 and 8 also count **medals awarded** (one per team per event), which is right for comparing countries. Mixing the two is a common mistake in this dataset.

## 🚀 Reproduce

```bash
pip install -r requirements.txt
python scripts/build_db.py      # downloads the CSVs (~41 MB) and builds data/olympics.db
python scripts/run_analysis.py  # runs all queries -> results/ and charts/
pytest                          # checks the findings
```

You can also open `data/olympics.db` in **DB Browser for SQLite** and run any file from `sql/`.

## 🗃️ Data

[120 years of Olympic history](https://github.com/rgriff23/Olympic_history) by Randi Griffin (scraped from sports-reference.com), also on Kaggle. It has two tables: `athlete_events` and `noc_regions` (NOC code → region; for example, the Soviet Union is mapped to Russia).

Note: some athlete names in the source lost their accented letters (for example "Bjrndalen" for Bjørndalen). They are kept as-is so the counts match the original dataset.

## 🛠️ Tech Stack

SQLite · SQL · Python (pandas, matplotlib) · pytest · GitHub Actions

## 📄 License

Code: [MIT](LICENSE) © 2026 Shumukh Alrashidi. Data: see the original source.
