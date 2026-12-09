
-- Zepto Festive Demand Plan
-- Part A: SQL Foundations

-- 1. Select all Pooja & Decor products
SELECT *
FROM skus
WHERE category = 'Pooja & Decor';


-- 2. Display all distinct product categories
SELECT DISTINCT category
FROM skus;


-- 3. Display the 3 most expensive products
SELECT *
FROM skus
ORDER BY unit_price_inr DESC
LIMIT 3;


-- 4. Select products from Sweets & Mithai or Pooja & Decor
SELECT *
FROM skus
WHERE category IN ('Sweets & Mithai', 'Pooja & Decor');


-- 5. Select products priced between 100 and 300 (inclusive)
SELECT *
FROM skus
WHERE unit_price_inr BETWEEN 100 AND 300;


-- 6. Find products whose names contain 'Box'
SELECT *
FROM skus
WHERE sku_name LIKE '%Box%';


-- 7. Find products with unknown lead time
SELECT *
FROM skus
WHERE lead_time_days IS NULL;


-- 8. Calculate 18% tax for each product
SELECT
    sku_name,
    unit_price_inr,
    ROUND(unit_price_inr * 0.18, 2) AS tax_amount
FROM skus;
