
-- Zepto Festive Demand Plan
-- Part A: Baseline, Festive Uplift and Plan Table

-- Query 1: Final SKU-level demand plan

WITH baseline AS (
    SELECT
        sku_id,
        AVG(units_sold) AS baseline_units,
        COUNT(*) AS clean_weeks
    FROM weekly_sales
    WHERE week_no BETWEEN 77 AND 88
      AND stockout_days = 0
    GROUP BY sku_id
),

pre_festive AS (
    SELECT
        sku_id,
        AVG(units_sold) AS pre_festive_units
    FROM weekly_sales
    WHERE week_no BETWEEN 25 AND 36
      AND stockout_days = 0
    GROUP BY sku_id
),

festive AS (
    SELECT
        sku_id,
        AVG(units_sold) AS festive_units
    FROM weekly_sales
    WHERE week_no BETWEEN 37 AND 40
      AND stockout_days = 0
    GROUP BY sku_id
),

sku_uplift AS (
    SELECT
        p.sku_id,
        f.festive_units / p.pre_festive_units AS sku_uplift
    FROM pre_festive p
    INNER JOIN festive f
        ON p.sku_id = f.sku_id
),

category_uplift AS (
    SELECT
        s.category,
        AVG(u.sku_uplift) AS category_uplift
    FROM sku_uplift u
    INNER JOIN skus s
        ON u.sku_id = s.sku_id
    GROUP BY s.category
),

current_baseline AS (
    SELECT
        b.sku_id,
        b.clean_weeks,
        b.baseline_units
    FROM baseline b
)

SELECT
    s.sku_id,
    s.sku_name,
    s.category,
    cb.clean_weeks,
    ROUND(cb.baseline_units, 2) AS baseline_units,
    ROUND(cu.category_uplift, 4) AS category_uplift,
    ROUND(cb.baseline_units * cu.category_uplift, 0)
        AS planned_weekly_units,
    co.committed_weekly_units
FROM current_baseline cb
INNER JOIN skus s
    ON cb.sku_id = s.sku_id
INNER JOIN category_uplift cu
    ON s.category = cu.category
INNER JOIN committed_orders co
    ON s.sku_id = co.sku_id
ORDER BY s.sku_id;


-- Query 2: Focus Weeks export
-- Clean weeks 77-88 for the 8 Focus List SKUs

WITH focus_list AS (
    SELECT 20 AS sku_id UNION ALL
    SELECT 6 UNION ALL
    SELECT 17 UNION ALL
    SELECT 13 UNION ALL
    SELECT 10 UNION ALL
    SELECT 11 UNION ALL
    SELECT 19 UNION ALL
    SELECT 1
)

SELECT
    ws.week_no,
    s.sku_id,
    s.sku_name,
    s.category,
    ws.units_sold
FROM weekly_sales ws
INNER JOIN skus s
    ON ws.sku_id = s.sku_id
INNER JOIN focus_list fl
    ON s.sku_id = fl.sku_id
WHERE ws.week_no BETWEEN 77 AND 88
  AND ws.stockout_days = 0
ORDER BY s.sku_id, ws.week_no;


-- Query 3: Category uplift using ALL weeks
-- No stockout filter is applied here.

WITH pre_festive_all AS (
    SELECT
        sku_id,
        AVG(units_sold) AS pre_festive_units
    FROM weekly_sales
    WHERE week_no BETWEEN 25 AND 36
    GROUP BY sku_id
),

festive_all AS (
    SELECT
        sku_id,
        AVG(units_sold) AS festive_units
    FROM weekly_sales
    WHERE week_no BETWEEN 37 AND 40
    GROUP BY sku_id
),

sku_uplift_all AS (
    SELECT
        p.sku_id,
        f.festive_units / p.pre_festive_units AS sku_uplift
    FROM pre_festive_all p
    INNER JOIN festive_all f
        ON p.sku_id = f.sku_id
)

SELECT
    s.category,
    ROUND(AVG(u.sku_uplift), 4)
        AS category_uplift_all_weeks
FROM sku_uplift_all u
INNER JOIN skus s
    ON u.sku_id = s.sku_id
GROUP BY s.category
ORDER BY s.category;


-- Analysis: Clean-week vs all-week category uplift
-- All-week uplift is lower than clean-week uplift across
-- all four categories.
-- Stockout weeks can suppress recorded sales because products
-- were not available for the full selling period.
-- Clean-week uplift is therefore used for demand planning
-- to reduce the effect of stockout-related sales limitations.
