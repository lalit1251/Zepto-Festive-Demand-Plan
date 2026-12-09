
import sqlite3

def fetch_rows(sql):
    conn = sqlite3.connect("zepto_festive.db")
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql).fetchall()]
    conn.close()
    return rows

# ---- write your code below this line ----

import csv

# Load weekly sales with SKU and calendar information
sales = fetch_rows("""
    SELECT
        ws.sku_id,
        s.sku_name,
        s.category,
        ws.week_no,
        ws.units_sold,
        ws.stockout_days,
        cw.season
    FROM weekly_sales ws
    JOIN skus s ON ws.sku_id = s.sku_id
    JOIN calendar_weeks cw ON ws.week_no = cw.week_no
    ORDER BY ws.sku_id, ws.week_no
""")

failures = 0

print("Python cross-check started successfully.")
print("Total joined sales records:", len(sales))


# Return clean sales values for a SKU and week range
def clean_values(rows, sku_id, first_week, last_week):
    return [
        row["units_sold"]
        for row in rows
        if row["sku_id"] == sku_id
        and first_week <= row["week_no"] <= last_week
        and row["stockout_days"] == 0
    ]


# Calculate average
def mean_of(values):
    if not values:
        return None
    return sum(values) / len(values)


# Calculate stockout incidence
def stockout_incidence(rows, season):
    season_rows = [
        row for row in rows
        if row["season"] == season
    ]

    stockout_rows = [
        row for row in season_rows
        if row["stockout_days"] > 0
    ]

    total = len(season_rows)
    affected = len(stockout_rows)

    incidence = affected * 100.0 / total if total else 0

    return total, affected, incidence


# Calculate baseline for each historical SKU
baseline_results = {}

for sku_id in range(1, 21):
    values = clean_values(sales, sku_id, 77, 88)

    baseline_results[sku_id] = {
        "clean_weeks": len(values),
        "baseline_units": mean_of(values)
    }


# Calculate clean-week SKU uplifts
category_sku_uplifts = {}

for sku_id in range(1, 21):
    pre_values = clean_values(sales, sku_id, 25, 36)
    festive_values = clean_values(sales, sku_id, 37, 40)

    pre_mean = mean_of(pre_values)
    festive_mean = mean_of(festive_values)

    if pre_mean is not None and pre_mean != 0 and festive_mean is not None:
        category = next(
            row["category"] for row in sales
            if row["sku_id"] == sku_id
        )

        uplift = festive_mean / pre_mean

        category_sku_uplifts.setdefault(
            category, []
        ).append(uplift)


# Calculate category-level average uplifts
category_uplifts = {
    category: mean_of(uplifts)
    for category, uplifts in category_sku_uplifts.items()
}


# Check the SQL-exported SKU plan
with open("sku_plan.csv", "r", encoding="utf-8") as file:
    plan_rows = list(csv.DictReader(file))

print("\nBASELINE AND UPLIFT VALIDATION")

for row in plan_rows:
    sku_id = int(row["sku_id"])

    sql_clean_weeks = int(row["clean_weeks"])
    sql_baseline = float(row["baseline_units"])
    sql_uplift = float(row["category_uplift"])

    python_baseline = baseline_results[sku_id]
    python_uplift = category_uplifts[row["category"]]

    baseline_match = (
        sql_clean_weeks == python_baseline["clean_weeks"]
        and round(sql_baseline, 2)
        == round(python_baseline["baseline_units"], 2)
    )

    uplift_match = (
        round(sql_uplift, 4)
        == round(python_uplift, 4)
    )

    if not baseline_match:
        failures += 1

    if not uplift_match:
        failures += 1

    status = "OK" if baseline_match and uplift_match else "FAIL"

    print(f"SKU {sku_id}: {status}")


# Check stockout incidence by season
print("\nSTOCKOUT INCIDENCE VALIDATION")

expected_stockouts = {
    "Festive": (80, 18),
    "Regular": (1680, 101)
}

for season in ["Festive", "Regular"]:
    total, affected, incidence = stockout_incidence(sales, season)

    expected_total, expected_affected = expected_stockouts[season]

    if total != expected_total:
        failures += 1

    if affected != expected_affected:
        failures += 1

    print(
        f"{season}: {incidence:.2f}% "
        f"({affected}/{total})"
    )


# Check category uplifts
print("\nCATEGORY UPLIFT VALIDATION")

expected_uplifts = {
    "Dry Fruits & Gifting": 2.0771,
    "Pooja & Decor": 3.0651,
    "Snacks & Beverages": 1.4270,
    "Sweets & Mithai": 2.4028
}

for category, expected in expected_uplifts.items():
    actual = round(category_uplifts[category], 4)

    if actual != expected:
        failures += 1

    print(f"{category}: {actual:.4f}")


# Final result
print("\nFINAL RESULT")

if failures == 0:
    print("ALL CHECKS PASSED")
else:
    print("CHECKS FAILED")
    print("Total mismatches:", failures)
