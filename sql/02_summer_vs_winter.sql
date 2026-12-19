-- Q2: Are more medals awarded in the Summer or the Winter Games?
-- Medal records count every member of a team; medals_awarded counts each team medal once.
SELECT
    season,
    COUNT(*)                                         AS medal_records,
    COUNT(DISTINCT games || '|' || event || '|' || medal) AS medals_awarded,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_records
FROM athlete_events
WHERE medal IS NOT NULL
GROUP BY season
ORDER BY medal_records DESC;
