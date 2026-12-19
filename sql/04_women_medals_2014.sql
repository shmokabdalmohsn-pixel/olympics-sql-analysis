-- Q4: How did female athletes perform at the 2014 Winter Olympics (Sochi)?
-- Techniques: conditional aggregation with SUM(CASE ...)
SELECT
    COUNT(*)                                          AS female_medal_records,
    SUM(CASE WHEN medal = 'Gold'   THEN 1 ELSE 0 END) AS gold,
    SUM(CASE WHEN medal = 'Silver' THEN 1 ELSE 0 END) AS silver,
    SUM(CASE WHEN medal = 'Bronze' THEN 1 ELSE 0 END) AS bronze,
    COUNT(DISTINCT sport)                             AS sports_with_medals,
    ROUND(100.0 * COUNT(*) / (
        SELECT COUNT(*) FROM athlete_events
        WHERE year = 2014 AND medal IS NOT NULL
    ), 1)                                             AS pct_of_all_2014_medals
FROM athlete_events
WHERE year = 2014 AND sex = 'F' AND medal IS NOT NULL;
