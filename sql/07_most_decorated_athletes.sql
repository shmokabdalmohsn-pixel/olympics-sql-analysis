-- Q7: Who are the 10 most decorated Olympians of all time?
-- Techniques: conditional aggregation, window function RANK()
SELECT
    RANK() OVER (ORDER BY COUNT(*) DESC)               AS rank,
    name,
    noc,
    SUM(CASE WHEN medal = 'Gold' THEN 1 ELSE 0 END)    AS gold,
    COUNT(*)                                           AS total_medals
FROM athlete_events
WHERE medal IS NOT NULL
GROUP BY id, name, noc
ORDER BY total_medals DESC, gold DESC
LIMIT 10;
