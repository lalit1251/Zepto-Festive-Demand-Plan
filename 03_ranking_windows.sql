
-- 1. Focus List: Top 2 SKUs in each category
-- by total units_sold across weeks 37-40

WITH festive_sku_sales AS (
    SELECT
        s.sku_id,
        s.sku_name,
        s.category,
        SUM(ws.units_sold) AS total_units
    FROM weekly_sales ws
    INNER JOIN skus s
        ON ws.sku_id = s.sku_id
    WHERE ws.week_no BETWEEN 37 AND 40
    GROUP BY
        s.sku_id,
        s.sku_name,
        s.category
),

ranked_skus AS (
    SELECT
        sku_id,
        sku_name,
        category,
        total_units,
        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY total_units DESC
        ) AS category_rank
    FROM festive_sku_sales
)

SELECT
    sku_id,
    sku_name,
    category,
    total_units,
    category_rank
FROM ranked_skus
WHERE category_rank <= 2
ORDER BY category, category_rank;


-- 2. Running total for Sweets & Mithai
-- across weeks 33-40

WITH weekly_category_sales AS (
    SELECT
        ws.week_no,
        SUM(ws.units_sold) AS units
    FROM weekly_sales ws
    INNER JOIN skus s
        ON ws.sku_id = s.sku_id
    WHERE s.category = 'Sweets & Mithai'
      AND ws.week_no BETWEEN 33 AND 40
    GROUP BY ws.week_no
)

SELECT
    week_no,
    units,
    SUM(units) OVER (
        ORDER BY week_no
    ) AS running_units
FROM weekly_category_sales
ORDER BY week_no;
