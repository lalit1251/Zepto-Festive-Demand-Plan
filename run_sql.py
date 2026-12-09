
import sqlite3
import sys
import csv

sql_file = sys.argv[1] if len(sys.argv) > 1 else "verify.sql"
export_mode = len(sys.argv) > 2 and sys.argv[2] == "--export"

conn = sqlite3.connect("zepto_festive.db")
cursor = conn.cursor()

with open(sql_file, "r", encoding="utf-8") as file:
    sql_script = file.read()

queries = [q.strip() for q in sql_script.split(";") if q.strip()]

for i, query in enumerate(queries, start=1):
    print("\n" + "=" * 50)
    print(f"QUERY {i}")
    print("=" * 50)

    cursor.execute(query)

    if cursor.description:
        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

        print(columns)
        for row in rows:
            print(row)

        if export_mode and sql_file == "04_plan.sql":
            if i == 1:
                filename = "sku_plan.csv"
            elif i == 2:
                filename = "focus_weeks.csv"
            else:
                filename = None

            if filename:
                with open(filename, "w", newline="", encoding="utf-8") as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(columns)
                    writer.writerows(rows)

                print(f"\nExported: {filename} ({len(rows)} rows)")

conn.close()

print("\nExecution completed successfully.")
