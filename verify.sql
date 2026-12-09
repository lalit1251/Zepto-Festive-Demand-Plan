/*
DATABASE VERIFICATION RESULTS
Project: Zepto Festive Demand Plan

1. Total SKUs: 21
2. Total Calendar Weeks: 92
3. Total Weekly Sales Records: 1760
4. Total Committed Orders: 20
5. Season Breakdown:
   Festive: 8 weeks
   Regular: 84 weeks

All database count checks passed.
*/
-- 1. Check total number of SKUs
SELECT COUNT(*) AS total_skus
FROM skus;

-- 2. Check total calendar weeks
SELECT COUNT(*) AS total_calendar_weeks
FROM calendar_weeks;

-- 3. Check total weekly sales records
SELECT COUNT(*) AS total_weekly_sales
FROM weekly_sales;

-- 4. Check total committed orders
SELECT COUNT(*) AS total_committed_orders
FROM committed_orders;

-- 5. Check Festive and Regular weeks
SELECT
    season,
    COUNT(*) AS total_weeks
FROM calendar_weeks
GROUP BY season
ORDER BY season;
