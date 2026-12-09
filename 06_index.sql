
-- Part E: Index Performance Analysis

-- BEFORE creating the index
-- Expected: SCAN weekly_sales

EXPLAIN QUERY PLAN
SELECT *
FROM weekly_sales
WHERE sku_id = 13;


-- Create an index on sku_id
CREATE INDEX idx_ws_sku
ON weekly_sales(sku_id);


-- AFTER creating the index
-- Expected: SEARCH weekly_sales USING INDEX idx_ws_sku (sku_id=?)

EXPLAIN QUERY PLAN
SELECT *
FROM weekly_sales
WHERE sku_id = 13;

-- Analysis:
-- Before indexing, SQLite performed a full table scan.
-- After indexing, SQLite used idx_ws_sku to search by sku_id.
-- sku_id is suitable for indexing because it is frequently
-- used to filter weekly_sales records.