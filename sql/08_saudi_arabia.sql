-- Q8: Saudi Arabia (KSA) at the Olympics: participation and medals.
-- Techniques: CTEs, de-duplicating team medals, LEFT JOIN, GROUP_CONCAT
WITH per_games AS (
    SELECT year, COUNT(DISTINCT id) AS athletes, COUNT(DISTINCT sport) AS sports
    FROM athlete_events
    WHERE noc = 'KSA'
    GROUP BY year
),
medals AS (
    SELECT DISTINCT year, medal, event
    FROM athlete_events
    WHERE noc = 'KSA' AND medal IS NOT NULL
)
SELECT
    p.year,
    p.athletes,
    p.sports,
    COUNT(m.medal)                                        AS medals_awarded,
    COALESCE(GROUP_CONCAT(m.medal || ': ' || m.event, '; '), '') AS medals_won
FROM per_games AS p
LEFT JOIN medals AS m ON m.year = p.year
GROUP BY p.year, p.athletes, p.sports
ORDER BY p.year;
