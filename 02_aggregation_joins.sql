-- Part A: Aggregation and Joins

-- Query 1: INNER JOIN - Category-wise sales and stockout analysis

SELECT
    s.category,
    SUM(ws.units_sold) AS total_units,
    SUM(ws.stockout_days) AS total_stockout_days
FROM skus s
INNER JOIN weekly_sales ws
    ON s.sku_id = ws.sku_id
GROUP BY s.category
HAVING SUM(ws.units_sold) > 300000
ORDER BY total_units DESC;


-- Query 2: LEFT JOIN - Sales weeks for every SKU

SELECT
    s.sku_id,
    s.sku_name,
    COUNT(ws.week_no) AS sku_weeks
FROM skus s
LEFT JOIN weekly_sales ws
    ON s.sku_id = ws.sku_id
GROUP BY s.sku_id, s.sku_name
ORDER BY sku_weeks ASC, s.sku_id;


-- Query 3: Stockout incidence by season

WITH season_totals AS (
    SELECT
        cw.season,
        COUNT(*) AS total_sku_weeks
    FROM weekly_sales ws
    INNER JOIN calendar_weeks cw
        ON ws.week_no = cw.week_no
    GROUP BY cw.season
),

season_stockouts AS (
    SELECT
        cw.season,
        SUM(
            CASE
                WHEN ws.stockout_days > 0 THEN 1
                ELSE 0
            END
        ) AS affected_sku_weeks
    FROM weekly_sales ws
    INNER JOIN calendar_weeks cw
        ON ws.week_no = cw.week_no
    GROUP BY cw.season
)

SELECT
    t.season,
    t.total_sku_weeks,
    s.affected_sku_weeks,
    ROUND(
        s.affected_sku_weeks * 100.0 / t.total_sku_weeks,
        2
    ) AS incidence_pct
FROM season_totals t
INNER JOIN season_stockouts s
    ON t.season = s.season
ORDER BY t.season;