# ==========================================================
# SECTION F: RECONCILE AND MONITOR
# Project: NovaMart Automated ETL Pipeline
# Purpose: Compare source, valid, rejected and loaded counts
# ==========================================================

import mysql.connector
from pathlib import Path
import pandas as pd

# Database connection settings
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": input("Enter MySQL root password: "),
    "database": "NovaMart_ETL_DB"
}

# Locate project folders
BASE_FOLDER = Path(__file__).parent
REPORT_FOLDER = BASE_FOLDER / "reports"

# Read source and validation data
source_data = pd.read_csv(BASE_FOLDER / "data" / "sales_orders.csv")
valid_data = pd.read_csv(REPORT_FOLDER / "valid_sales.csv")
rejected_data = pd.read_csv(REPORT_FOLDER / "rejected_sales.csv")

print("\n" + "=" * 55)
print("SECTION F: RECONCILE AND MONITOR")
print("=" * 55)

connection = mysql.connector.connect(**DB_CONFIG)
cursor = connection.cursor()

# Get the latest ETL run ID
cursor.execute("""
    SELECT run_id, loaded_count
    FROM etl_run_log
    ORDER BY run_id DESC
    LIMIT 1
""")

run_result = cursor.fetchone()
run_id = run_result[0]
logged_loaded_count = run_result[1]

# Count records currently loaded in MySQL
cursor.execute("SELECT COUNT(*) FROM sales")
database_count = cursor.fetchone()[0]

# Calculate reconciliation counts
source_count = len(source_data)
valid_count = len(valid_data)
rejected_count = len(rejected_data)
loaded_count = database_count

# Display record counts
print("\nSource Records:", source_count)
print("Valid Records:", valid_count)
print("Rejected Records:", rejected_count)
print("Loaded Records:", loaded_count)

# Verify source record reconciliation
print("\n===== RECONCILIATION CHECK =====")

if source_count == valid_count + rejected_count:
    print("Source reconciliation: PASSED")
else:
    print("Source reconciliation: FAILED")

if valid_count == loaded_count:
    print("Load reconciliation: PASSED")
else:
    print("Load reconciliation: FAILED")

# Check duplicate order IDs in the database
cursor.execute("""
    SELECT order_id, COUNT(*)
    FROM sales
    GROUP BY order_id
    HAVING COUNT(*) > 1
""")

duplicates = cursor.fetchall()

print("\nDuplicate Order IDs:", len(duplicates))

# Determine ETL status
if source_count != valid_count + rejected_count:
    final_status = "failed"
elif loaded_count == valid_count and len(duplicates) == 0:
    final_status = "success"
else:
    final_status = "partial_success"

# Update the ETL run status
cursor.execute("""
    UPDATE etl_run_log
    SET status = %s,
        loaded_count = %s
    WHERE run_id = %s
""", (final_status, loaded_count, run_id))

connection.commit()

print("\nFinal ETL Status:", final_status)

# Save reconciliation report
reconciliation_report = pd.DataFrame([{
    "run_id": run_id,
    "source_count": source_count,
    "valid_count": valid_count,
    "rejected_count": rejected_count,
    "loaded_count": loaded_count,
    "duplicate_count": len(duplicates),
    "status": final_status
}])

reconciliation_report.to_csv(
    REPORT_FOLDER / "reconciliation_report.csv",
    index=False
)

print("\nReconciliation report saved successfully!")

cursor.close()
connection.close()