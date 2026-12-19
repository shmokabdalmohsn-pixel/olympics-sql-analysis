-- Q5: Top 10 regions by medals actually awarded (a team gold counts once, not once per player).
-- Techniques: CTE, SELECT DISTINCT to de-duplicate team medals, JOIN
WITH medals AS (
    SELECT DISTINCT games, event, medal, noc
    FROM athlete_events
    WHERE medal IS NOT NULL
)
SELECT
    COALESCE(r.region, m.noc)                            AS region,
    SUM(CASE WHEN m.medal = 'Gold'   THEN 1 ELSE 0 END) AS gold,
    SUM(CASE WHEN m.medal = 'Silver' THEN 1 ELSE 0 END) AS silver,
    SUM(CASE WHEN m.medal = 'Bronze' THEN 1 ELSE 0 END) AS bronze,
    COUNT(*)                                             AS total
FROM medals AS m
LEFT JOIN noc_regions AS r ON r.noc = m.noc
GROUP BY COALESCE(r.region, m.noc)
ORDER BY gold DESC, total DESC
LIMIT 10;
