
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter


# --------------------------------------------------
# READ CSV FILES
# --------------------------------------------------

def read_csv(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


plan = read_csv("sku_plan.csv")
focus = read_csv("focus_weeks.csv")


# --------------------------------------------------
# CREATE WORKBOOK
# --------------------------------------------------

wb = Workbook()

# Ask Excel to calculate formulas when the workbook opens
wb.calculation.fullCalcOnLoad = True
wb.calculation.forceFullCalc = True
wb.calculation.calcMode = "auto"

header_fill = PatternFill(
    fill_type="solid",
    fgColor="1F4E78"
)

header_font = Font(
    bold=True,
    color="FFFFFF"
)


def format_sheet(ws):
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for column in ws.columns:
        max_length = max(
            len(str(cell.value or ""))
            for cell in column
        )

        ws.column_dimensions[
            get_column_letter(column[0].column)
        ].width = min(max_length + 3, 35)


# --------------------------------------------------
# SHEET 1: PLAN
# --------------------------------------------------

ws = wb.active
ws.title = "Plan"

plan_headers = [
    "sku_id",
    "sku_name",
    "category",
    "clean_weeks",
    "baseline_units",
    "category_uplift",
    "planned_weekly_units",
    "committed_weekly_units"
]

ws.append(plan_headers)

for row in plan:
    ws.append([
        int(row["sku_id"]),
        row["sku_name"],
        row["category"],
        int(row["clean_weeks"]),
        float(row["baseline_units"]),
        float(row["category_uplift"]),
        float(row["planned_weekly_units"]),
        float(row["committed_weekly_units"])
    ])

format_sheet(ws)


# --------------------------------------------------
# SHEET 2: FOCUS WEEKS
# --------------------------------------------------

ws = wb.create_sheet("Focus Weeks")

focus_headers = [
    "week_no",
    "sku_id",
    "sku_name",
    "category",
    "units_sold"
]

ws.append(focus_headers)

for row in focus:
    ws.append([
        int(row["week_no"]),
        int(row["sku_id"]),
        row["sku_name"],
        row["category"],
        int(row["units_sold"])
    ])

format_sheet(ws)


# --------------------------------------------------
# SHEET 3: CATEGORY VIEW
# --------------------------------------------------

ws = wb.create_sheet("Category View")

ws.append([
    "category",
    "planned_units",
    "committed_units",
    "gap_units"
])

categories = list(dict.fromkeys(
    row["category"] for row in plan
))

for category in categories:
    ws.append([category])

for row_num in range(2, len(categories) + 2):

    ws.cell(
        row=row_num,
        column=2,
        value=(
            f'=SUMIF(Plan!$C$2:$C$21,A{row_num},'
            f'Plan!$G$2:$G$21)'
        )
    )

    ws.cell(
        row=row_num,
        column=3,
        value=(
            f'=SUMIF(Plan!$C$2:$C$21,A{row_num},'
            f'Plan!$H$2:$H$21)'
        )
    )

    ws.cell(
        row=row_num,
        column=4,
        value=f'=C{row_num}-B{row_num}'
    )

format_sheet(ws)


# --------------------------------------------------
# SHEET 4: FOCUS STATS
# --------------------------------------------------

ws = wb.create_sheet("Focus Stats")

stats_headers = [
    "sku_id",
    "sku_name",
    "category",
    "n_weeks",
    "baseline_mean",
    "median",
    "mean_minus_median",
    "sd",
    "standard_error",
    "margin_of_error",
    "CI_low",
    "CI_high",
    "category_uplift",
    "planned_units",
    "committed_units",
    "planned_sd",
    "cover_probability",
    "status",
    "full_cover_level",
    "topup_units",
    "shape_flag",
    "Matches Part A?"
]

ws.append(stats_headers)

# Focus SKU order from the project brief
focus_ids = [20, 6, 17, 13, 10, 11, 19, 1]

# Focus Weeks data occupies rows 2 to 93
# Plan data occupies rows 2 to 21

# Helper columns: one cell for each Focus Weeks record
helper_start_col = 23
helper_end_col = helper_start_col + len(focus) - 1

# Hide helper columns after creating formulas
for col in range(helper_start_col, helper_end_col + 1):
    ws.column_dimensions[get_column_letter(col)].hidden = True

for row_num, sku_id in enumerate(focus_ids, start=2):

    # SKU ID is the input key
    ws.cell(row=row_num, column=1, value=sku_id)

    # B: SKU name - VLOOKUP exact match
    ws.cell(
        row=row_num,
        column=2,
        value=(
            f'=VLOOKUP(A{row_num},'
            f'Plan!$A$2:$H$21,2,FALSE)'
        )
    )

    # C: Category - VLOOKUP exact match
    ws.cell(
        row=row_num,
        column=3,
        value=(
            f'=VLOOKUP(A{row_num},'
            f'Plan!$A$2:$H$21,3,FALSE)'
        )
    )

    # D: Number of clean weeks
    ws.cell(
        row=row_num,
        column=4,
        value=(
            f'=COUNTIF(\'Focus Weeks\'!$B$2:$B$93,A{row_num})'
        )
    )

    # E: Baseline mean
    ws.cell(
        row=row_num,
        column=5,
        value=(
            f'=AVERAGEIF(\'Focus Weeks\'!$B$2:$B$93,'
            f'A{row_num},\'Focus Weeks\'!$E$2:$E$93)'
        )
    )

    # Helper cells: retain units only for the current SKU
    for index, focus_row in enumerate(focus, start=2):
        helper_col = helper_start_col + index - 2
        focus_excel_row = index

        ws.cell(
            row=row_num,
            column=helper_col,
            value=(
                f'=IF(\'Focus Weeks\'!$B${focus_excel_row}=$A{row_num},'
                f'\'Focus Weeks\'!$E${focus_excel_row},"")'
            )
        )

    # F: Median
    first_helper = get_column_letter(helper_start_col)
    last_helper = get_column_letter(helper_end_col)

    ws.cell(
        row=row_num,
        column=6,
        value=f'=MEDIAN({first_helper}{row_num}:{last_helper}{row_num})'
    )

    # G: Mean minus median
    ws.cell(
        row=row_num,
        column=7,
        value=f'=E{row_num}-F{row_num}'
    )

    # H: Sample standard deviation
    ws.cell(
        row=row_num,
        column=8,
        value=f'=STDEV({first_helper}{row_num}:{last_helper}{row_num})'
    )


    # I: Standard error
    ws.cell(
        row=row_num,
        column=9,
        value=f'=H{row_num}/SQRT(D{row_num})'
    )

    # J: 95% margin of error
    ws.cell(
        row=row_num,
        column=10,
        value=f'=1.96*I{row_num}'
    )

    # K: Lower confidence interval
    ws.cell(
        row=row_num,
        column=11,
        value=f'=E{row_num}-J{row_num}'
    )

    # L: Upper confidence interval
    ws.cell(
        row=row_num,
        column=12,
        value=f'=E{row_num}+J{row_num}'
    )

    # M: Category uplift - VLOOKUP exact match
    ws.cell(
        row=row_num,
        column=13,
        value=(
            f'=VLOOKUP(A{row_num},'
            f'Plan!$A$2:$H$21,6,FALSE)'
        )
    )

    # N: Planned weekly units - VLOOKUP exact match
    ws.cell(
        row=row_num,
        column=14,
        value=(
            f'=VLOOKUP(A{row_num},'
            f'Plan!$A$2:$H$21,7,FALSE)'
        )
    )

    # O: Committed weekly units - VLOOKUP exact match
    ws.cell(
        row=row_num,
        column=15,
        value=(
            f'=VLOOKUP(A{row_num},'
            f'Plan!$A$2:$H$21,8,FALSE)'
        )
    )

    # P: Planned standard deviation
    ws.cell(
        row=row_num,
        column=16,
        value=f'=H{row_num}*M{row_num}'
    )

    # Q: Probability that demand is within committed units
    ws.cell(
        row=row_num,
        column=17,
        value=(
            f'=NORMDIST(O{row_num},N{row_num},'
            f'P{row_num},TRUE)'
        )
    )

    # R: Coverage status
    ws.cell(
        row=row_num,
        column=18,
        value=(
            f'=IF(Q{row_num}>=0.80,'
            f'"Covered","Top-up needed")'
        )
    )

    # S: Full cover level
    ws.cell(
        row=row_num,
        column=19,
        value=f'=N{row_num}+2*P{row_num}'
    )

    # T: Top-up units
    ws.cell(
        row=row_num,
        column=20,
        value=(
            f'=IF(R{row_num}="Top-up needed",'
            f'ROUND(MAX(0,S{row_num}-O{row_num}),0),0)'
        )
    )

    # U: Shape flag
    ws.cell(
        row=row_num,
        column=21,
        value=(
            f'=IF(ABS(G{row_num})>0.5*H{row_num},'
            f'"Review","OK")'
        )
    )

    # V: Reconciliation with Part A
    ws.cell(
        row=row_num,
        column=22,
        value=(
            f'=IF(AND('
            f'ROUND(E{row_num},2)='
            f'ROUND(VLOOKUP(A{row_num},'
            f'Plan!$A$2:$H$21,5,FALSE),2),'
            f'D{row_num}='
            f'VLOOKUP(A{row_num},'
            f'Plan!$A$2:$H$21,4,FALSE)'
            f'),"Yes","No")'
        )
    )

format_sheet(ws)


# --------------------------------------------------
# NUMBER FORMATTING
# --------------------------------------------------

# Plan sheet
ws = wb["Plan"]

for row in range(2, ws.max_row + 1):
    ws.cell(row, 5).number_format = "#,##0.00"
    ws.cell(row, 6).number_format = "0.0000"
    ws.cell(row, 7).number_format = "#,##0"
    ws.cell(row, 8).number_format = "#,##0"


# Category View
ws = wb["Category View"]

for row in range(2, ws.max_row + 1):
    for col in range(2, 5):
        ws.cell(row, col).number_format = "#,##0"


# Focus Stats
ws = wb["Focus Stats"]

for row in range(2, ws.max_row + 1):

    for col in range(5, 17):
        ws.cell(row, col).number_format = "#,##0.00"

    ws.cell(row, 13).number_format = "0.0000"
    ws.cell(row, 17).number_format = "0.00%"

    for col in [14, 15, 19, 20]:
        ws.cell(row, col).number_format = "#,##0"


# --------------------------------------------------
# CONDITIONAL FORMATTING ON COVER PROBABILITY
# --------------------------------------------------

last_row = ws.max_row

# Below 80%: warning
ws.conditional_formatting.add(
    f"Q2:Q{last_row}",
    CellIsRule(
        operator="lessThan",
        formula=["0.8"],
        fill=PatternFill(
            fill_type="solid",
            fgColor="FFC7CE"
        )
    )
)

# 80% or above: covered
ws.conditional_formatting.add(
    f"Q2:Q{last_row}",
    CellIsRule(
        operator="greaterThanOrEqual",
        formula=["0.8"],
        fill=PatternFill(
            fill_type="solid",
            fgColor="C6EFCE"
        )
    )
)


# --------------------------------------------------
# SAVE WORKBOOK
# --------------------------------------------------

filename = "Zepto_Festive_Analysis.xlsx"

wb.save(filename)

print("Workbook created successfully:", filename)
print("Sheets:", wb.sheetnames)
print("Plan rows:", len(plan))
print("Focus Weeks rows:", len(focus))
print("Focus Stats rows:", len(focus_ids))
print("Excel formulas added successfully.")
