-- Q1: Which athletes won medals at three or more different Olympic Games years?
-- Techniques: GROUP BY, COUNT(DISTINCT), HAVING
SELECT
    name,
    noc,
    COUNT(DISTINCT year) AS medal_years,
    COUNT(*)             AS total_medals,
    MIN(year)            AS first_medal,
    MAX(year)            AS last_medal
FROM athlete_events
WHERE medal IS NOT NULL
GROUP BY id, name, noc
HAVING COUNT(DISTINCT year) >= 3
ORDER BY medal_years DESC, total_medals DESC
LIMIT 15;
