-- name: overview
SELECT COUNT(DISTINCT match_no) AS matches, SUM(total_runs) AS runs,
       SUM(runs_of_bat = 6) AS sixes, SUM(runs_of_bat = 4) AS fours
FROM deliveries WHERE is_super_over = 0;

-- name: phase_run_rate
SELECT phase, ROUND(SUM(total_runs) * 6.0 / SUM(is_legal), 2) AS run_rate
FROM deliveries WHERE is_super_over = 0
GROUP BY phase;

-- name: top_batters
SELECT striker, SUM(runs_of_bat) AS runs
FROM deliveries WHERE is_super_over = 0
GROUP BY striker ORDER BY runs DESC LIMIT 10;

-- name: top_bowlers
SELECT bowler, SUM(is_bowler_wicket) AS wickets
FROM deliveries WHERE is_super_over = 0
GROUP BY bowler ORDER BY wickets DESC LIMIT 10;

-- name: venue_scores
WITH innings_totals AS (
    SELECT venue, match_no, SUM(total_runs) AS score
    FROM deliveries WHERE innings = 1
    GROUP BY venue, match_no
)
SELECT venue, ROUND(AVG(score), 1) AS avg_score
FROM innings_totals
GROUP BY venue ORDER BY avg_score DESC;