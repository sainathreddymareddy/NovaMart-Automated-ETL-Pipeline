
# ==========================================================
# SECTION G: RECOVERY AND RE-RUN
# Project: NovaMart Automated ETL Pipeline
# Purpose: Simulate failure and roll back incomplete loading
# ==========================================================

import pandas as pd
import mysql.connector
from pathlib import Path
from getpass import getpass

# Locate transformed sales data
BASE_FOLDER = Path(__file__).parent
REPORT_FOLDER = BASE_FOLDER / "reports"

# MySQL connection settings
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": getpass("Enter MySQL root password: "),
    "database": "NovaMart_ETL_DB"
}

# Read transformed records
sales = pd.read_csv(REPORT_FOLDER / "transformed_sales.csv")

connection = None

print("\n" + "=" * 55)
print("SECTION G: RECOVERY AND RE-RUN")
print("=" * 55)

try:
    # Connect to MySQL
    connection = mysql.connector.connect(**DB_CONFIG)
    cursor = connection.cursor()

    # Start a transaction
    connection.start_transaction()

    print("\nSimulating pipeline failure...")

    # Attempt to insert 10 records
    for _, row in sales.head(10).iterrows():

        cursor.execute("""
            INSERT INTO sales
            (order_id, order_date, customer_id, product_id,
             store_id, quantity, unit_price, discount,
             gross_amount, net_sales)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            row["order_id"],
            pd.to_datetime(row["order_date"]).date(),
            row["customer_id"],
            row["product_id"],
            row["store_id"],
            int(row["quantity"]),
            float(row["unit_price"]),
            float(row["discount"]),
            float(row["gross_amount"]),
            float(row["net_sales"])
        ))

    # Force a failure to test recovery
    raise Exception("Simulated failure during data loading")

except Exception as error:

    print("\nPipeline failure detected:", error)

    # Undo all incomplete inserts
    if connection and connection.is_connected():
        connection.rollback()

    print("Recovery action: Database transaction rolled back.")
    print("Incomplete records were not saved.")

finally:
    # Close database connection
    if connection and connection.is_connected():
        cursor.close()
        connection.close()

print("\nRecovery simulation completed.")
print("Next: Run loading.py to reload the complete batch.")
