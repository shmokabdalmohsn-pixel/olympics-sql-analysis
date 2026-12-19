-- Q3: Which 5 countries have won the most silver medal records?
-- Techniques: JOIN with the region lookup table, GROUP BY, ORDER BY, LIMIT
SELECT
    a.noc,
    COALESCE(r.region, a.noc) AS region,
    COUNT(*)                  AS silver_medals
FROM athlete_events AS a
LEFT JOIN noc_regions AS r ON r.noc = a.noc
WHERE a.medal = 'Silver'
GROUP BY a.noc, r.region
ORDER BY silver_medals DESC
LIMIT 5;
