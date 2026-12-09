# Zepto Festive Demand Plan

## Project Overview

The **Zepto Festive Demand Plan** is a data analytics project designed to estimate festive-season product demand and identify inventory gaps across different product categories.

The project uses historical weekly sales data to calculate baseline demand, measure festive demand uplift, evaluate stockout patterns, and prepare SKU-level inventory recommendations for the upcoming festive season.

The objective is to help inventory and category teams make data-driven procurement and replenishment decisions.

## Project Objectives

- Analyze historical sales performance across 20 existing SKUs.
- Generate a dataset containing 21 SKUs, including one newly launched product.
- Calculate baseline demand using clean sales weeks.
- Measure festive demand uplift at SKU and category levels.
- Identify the top two festive-performing SKUs in each category.
- Analyze stockout incidence across festive and regular seasons.
- Compare planned demand with committed inventory.
- Identify products requiring additional inventory.
- Validate SQL calculations independently using Python.
- Present findings through an Excel analysis workbook and a decision memo.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data generation and independent validation |
| SQLite | Database management and SQL analysis |
| SQL | Data aggregation, joins, CTEs and window functions |
| Pandas / OpenPyXL | Spreadsheet preparation and analysis |
| Microsoft Excel | Demand planning and statistical analysis |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
Zepto-Festive-Demand-Plan/
│
├── generate_data.py
├── zepto_festive.db
│
├── verify.sql
├── 01_foundations.sql
├── 02_aggregation_joins.sql
├── 03_ranking_windows.sql
├── 04_plan.sql
├── 05_holdback.sql
├── 06_index.sql
│
├── sku_plan.csv
├── focus_weeks.csv
│
├── cross_check.py
├── python_check_output.txt
│
├── Zepto_Festive_Analysis.xlsx
│
├── docs/
│   └── decision_memo.md
│
├── ai_log.md
│
└── README.md
```

## Dataset Description

The project uses simulated weekly sales data with the following structure:

| Dataset | Records |
|---|---:|
| SKUs | 21 |
| Calendar weeks | 92 |
| Weekly sales records | 1,760 |
| Committed orders | 20 |

The historical dataset contains 20 existing SKUs across four product categories. One additional SKU represents a new product launch without historical sales records.

The analysis covers 88 historical weeks and four future festive planning weeks.

## Product Categories

1. Dry Fruits & Gifting
2. Pooja & Decor
3. Snacks & Beverages
4. Sweets & Mithai

## Methodology

### 1. Data Generation and Database Setup

- Generate reproducible sample data using Python.
- Use a fixed random seed of 2026.
- Store SKU, calendar, weekly sales and committed order information in SQLite.
- Verify database record counts and season distribution.

### 2. Exploratory SQL Analysis

SQL queries are used to perform:

- Filtering and sorting.
- Aggregate calculations.
- INNER JOIN and LEFT JOIN operations.
- Common Table Expressions (CTEs).
- Window functions and SKU ranking.
- Running sales totals.
- Stockout incidence analysis.

### 3. Baseline Demand Calculation

Baseline demand is calculated using the average units sold during clean weeks 77–88.

A clean week is defined as a week with zero stockout days.

### 4. Festive Demand Uplift

SKU-level festive uplift is calculated as:

Festive Uplift = Average Clean Festive Sales / Average Clean Pre-Festive Sales

The category-level uplift is calculated as the simple average of eligible SKU-level uplift values within each category.

Planned weekly demand is calculated as:

Planned Weekly Units = Baseline Units × Category Uplift

### 5. Stockout Analysis

Stockout incidence is calculated separately for festive and regular seasons.

The project also compares clean-week and all-week festive uplift values to understand how stockout-related sales limitations can affect observed demand.

### 6. Inventory Hold-back Analysis

Historical performance during weeks 85–88 is compared with the clean-week baseline from weeks 73–84.

The percentage gap is calculated at SKU level and averaged by category.

### 7. Python Cross-Validation

Python independently recalculates:

- SKU baseline demand.
- Clean-week counts.
- Category-level festive uplift.
- Seasonal stockout incidence.

The Python results are compared with SQL-generated outputs to identify mismatches.

### 8. Excel Analysis

The Excel workbook contains four sheets:

| Sheet | Description |
|---|---|
| Plan | Final SKU-level demand plan |
| Focus Weeks | Clean weekly sales for the eight Focus List SKUs |
| Category View | Category-level planned and committed inventory comparison |
| Focus Stats | Statistical analysis, cover probability and top-up recommendations |

Focus Stats includes mean, median, standard deviation, standard error, confidence intervals, cover probability, full cover level and top-up quantities.

## Key Analysis Results

### Category Festive Uplift

| Category | Clean-week uplift |
|---|---:|
| Dry Fruits & Gifting | 2.0771 |
| Pooja & Decor | 3.0651 |
| Snacks & Beverages | 1.4270 |
| Sweets & Mithai | 2.4028 |

### Stockout Incidence

| Season | Affected SKU-weeks | Total SKU-weeks | Incidence |
|---|---:|---:|---:|
| Festive | 18 | 80 | 22.50% |
| Regular | 101 | 1,680 | 6.01% |

### Inventory Coverage Findings

- Eight SKUs were selected for detailed analysis.
- Three SKUs meet the 80% cover-probability threshold.
- Five SKUs require additional inventory coverage.
- Total recommended top-up quantity: **2,117 units**.
- All eight SKUs successfully reconcile with Part A.

## How to Run the Project

### Prerequisites

- Python 3.11 or compatible version.
- SQLite.
- Visual Studio Code.
- Microsoft Excel.

Install the required spreadsheet library:

```bash
pip install openpyxl
```

### Step 1: Generate the Database

```bash
python generate_data.py
```

### Step 2: Verify the Database

Execute:

```text
verify.sql
```

Confirm that all expected database counts are correct.

### Step 3: Run SQL Analysis

Execute the SQL scripts in the following order:

```text
01_foundations.sql
02_aggregation