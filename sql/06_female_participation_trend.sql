-- Q6: How has the share of female athletes at the Summer Games changed over time?
-- Counts each athlete once per Games (an athlete can enter several events).
SELECT
    year,
    COUNT(DISTINCT id)                                       AS athletes,
    COUNT(DISTINCT CASE WHEN sex = 'F' THEN id END)          AS female_athletes,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN sex = 'F' THEN id END)
                / COUNT(DISTINCT id), 1)                     AS female_pct
FROM athlete_events
WHERE season = 'Summer'
GROUP BY year
ORDER BY year;
