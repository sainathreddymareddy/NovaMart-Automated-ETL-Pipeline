
# ==========================================================
# SECTION E: LOAD WITH RUN CONTROL
# Project: NovaMart Automated ETL Pipeline
# Purpose: Load corrected records into MySQL and log the run
# ==========================================================

import pandas as pd
import mysql.connector
from pathlib import Path
from datetime import datetime
from getpass import getpass

# Locate project folders
BASE_FOLDER = Path(__file__).parent
DATA_FOLDER = BASE_FOLDER / "data"
REPORT_FOLDER = BASE_FOLDER / "reports"

# MySQL connection settings
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": getpass("Enter MySQL root password: "),
    "database": "NovaMart_ETL_DB"
}

# Read corrected datasets
sales = pd.read_csv(REPORT_FOLDER / "transformed_sales.csv")
customers = pd.read_csv(DATA_FOLDER / "customers.csv")
products = pd.read_csv(DATA_FOLDER / "products.csv")
stores = pd.read_csv(DATA_FOLDER / "stores.csv")

# Initialise ETL run details
run_start = datetime.now()
loaded_count = 0
status = "running"
error_details = None
connection = None

# Source and validation counts
source_count = len(pd.read_csv(DATA_FOLDER / "sales_orders.csv"))
valid_count = len(sales)
rejected_count = len(pd.read_csv(REPORT_FOLDER / "rejected_sales.csv"))

print("\n" + "=" * 55)
print("SECTION E: LOAD WITH RUN CONTROL")
print("=" * 55)

try:
    # Connect to MySQL database
    connection = mysql.connector.connect(**DB_CONFIG)
    cursor = connection.cursor()

    # Create a new ETL execution log
    cursor.execute("""
        INSERT INTO etl_run_log
        (batch_name, status, start_time, source_count,
         valid_count, rejected_count, loaded_count)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        "NovaMart_Batch_1_Corrected",
        "running",
        run_start,
        source_count,
        valid_count,
        rejected_count,
        0
    ))

    run_id = cursor.lastrowid
    connection.commit()

    print("ETL Run ID:", run_id)

    # Clear old sales records before corrected reload
    cursor.execute("DELETE FROM sales")

    # Load customer master records
    for _, row in customers.iterrows():
        cursor.execute("""
            INSERT INTO customers
            (customer_id, customer_name, email, city, registration_date)
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            customer_name = VALUES(customer_name),
            email = VALUES(email),
            city = VALUES(city),
            registration_date = VALUES(registration_date)
        """, tuple(row))

    # Load product master records
    for _, row in products.iterrows():
        cursor.execute("""
            INSERT INTO products
            (product_id, product_name, category, standard_price, active_flag)
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            product_name = VALUES(product_name),
            category = VALUES(category),
            standard_price = VALUES(standard_price),
            active_flag = VALUES(active_flag)
        """, tuple(row))

    # Load store master records
    for _, row in stores.iterrows():
        cursor.execute("""
            INSERT INTO stores
            (store_id, store_name, city, region)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            store_name = VALUES(store_name),
            city = VALUES(city),
            region = VALUES(region)
        """, tuple(row))

    # Load corrected sales records
    for _, row in sales.iterrows():
        cursor.execute("""
            INSERT INTO sales
            (order_id, order_date, customer_id, product_id,
             store_id, quantity, unit_price, discount,
             gross_amount, net_sales)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            row["order_id"],
            row["order_date"],
            row["customer_id"],
            row["product_id"],
            row["store_id"],
            int(row["quantity"]),
            row["unit_price"],
            row["discount"],
            row["gross_amount"],
            row["net_sales"]
        ))

        loaded_count += 1

    # Complete the database transaction
    connection.commit()
    status = "success"

except Exception as error:
    # Roll back unsuccessful database operations
    status = "failed"
    error_details = str(error)

    if connection and connection.is_connected():
        connection.rollback()

finally:
    # Record final execution details
    run_end = datetime.now()

    if connection and connection.is_connected():
        if "run_id" in locals():
            cursor.execute("""
                UPDATE etl_run_log
                SET status = %s,
                    end_time = %s,
                    loaded_count = %s,
                    error_details = %s
                WHERE run_id = %s
            """, (
                status, run_end, loaded_count,
                error_details, run_id
            ))

            connection.commit()

        cursor.close()
        connection.close()

# Display ETL execution summary
print("\nETL STATUS:", status)
print("Source Records:", source_count)
print("Valid Records:", valid_count)
print("Rejected Records:", rejected_count)
print("Loaded Records:", loaded_count)
print("Error Details:", error_details)

print("\nETL loading process completed!")
