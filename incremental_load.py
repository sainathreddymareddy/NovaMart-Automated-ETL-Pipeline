
# ==========================================================
# SECTION J: INCREMENTAL DATA LOADING
# Project: NovaMart Automated ETL Pipeline
# Purpose: Validate and load only new Batch 2 records
# ==========================================================

import pandas as pd
import mysql.connector
from pathlib import Path
from getpass import getpass

# ----------------------------------------------------------
# 1. PROJECT PATHS
# ----------------------------------------------------------

BASE_FOLDER = Path(__file__).parent
DATA_FOLDER = BASE_FOLDER / "data"
REPORT_FOLDER = BASE_FOLDER / "reports"

# ----------------------------------------------------------
# 2. MYSQL CONNECTION SETTINGS
# ----------------------------------------------------------

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": getpass("Enter MySQL root password: "),
    "database": "NovaMart_ETL_DB"
}

# ----------------------------------------------------------
# 3. READ BATCH 2 AND MASTER DATA
# ----------------------------------------------------------

sales = pd.read_csv(DATA_FOLDER / "sales_orders_batch2.csv")

customers = pd.read_csv(DATA_FOLDER / "customers.csv")
products = pd.read_csv(DATA_FOLDER / "products.csv")
stores = pd.read_csv(DATA_FOLDER / "stores.csv")

# Store valid and rejected records
valid_records = []
rejected_records = []

# Master data reference IDs
customer_ids = set(customers["customer_id"].astype(str))
product_ids = set(products["product_id"].astype(str))
store_ids = set(stores["store_id"].astype(str))

print("\n" + "=" * 55)
print("SECTION J: INCREMENTAL DATA LOADING")
print("=" * 55)

connection = None

try:
    # ------------------------------------------------------
    # 4. CONNECT TO MYSQL
    # ------------------------------------------------------

    connection = mysql.connector.connect(**DB_CONFIG)
    cursor = connection.cursor()

    # Get order IDs already loaded in the warehouse
    cursor.execute("SELECT order_id FROM sales")
    existing_ids = {row[0] for row in cursor.fetchall()}

    # Track duplicates within Batch 2
    seen_ids = set()

    # ------------------------------------------------------
    # 5. VALIDATE BATCH 2 RECORDS
    # ------------------------------------------------------

    for _, row in sales.iterrows():

        reasons = []

        order_id = str(row["order_id"]).strip()

        # Check duplicate order IDs
        if order_id in existing_ids or order_id in seen_ids:
            reasons.append("Duplicate order ID")

        seen_ids.add(order_id)

        # Check required fields
        required_fields = [
            "order_id", "order_date", "customer_id",
            "product_id", "quantity", "unit_price",
            "discount", "store_id"
        ]

        if any(pd.isna(row[field]) for field in required_fields):
            reasons.append("Missing required field")

        # Check quantity
        try:
            quantity = int(row["quantity"])

            if quantity <= 0:
                reasons.append("Invalid quantity")

        except (ValueError, TypeError):
            quantity = None
            reasons.append("Invalid quantity")

        # Check unit price and discount
        try:
            unit_price = float(row["unit_price"])
            discount = float(row["discount"])

            if unit_price < 0:
                reasons.append("Invalid unit price")

            if discount < 0:
                reasons.append("Invalid discount")

            gross_amount = (
                quantity * unit_price if quantity is not None else 0
            )

            if discount > gross_amount:
                reasons.append("Discount exceeds gross amount")

        except (ValueError, TypeError):
            unit_price = 0
            discount = 0
            gross_amount = 0
            reasons.append("Invalid price or discount")

        # Check order date
        try:
            order_date = pd.to_datetime(
                row["order_date"], errors="raise"
            ).date()

        except (ValueError, TypeError):
            order_date = None
            reasons.append("Invalid order date")

        # Check customer, product and store references
        if str(row["customer_id"]) not in customer_ids:
            reasons.append("Invalid customer ID")

        if str(row["product_id"]) not in product_ids:
            reasons.append("Invalid product ID")

        if str(row["store_id"]) not in store_ids:
            reasons.append("Invalid store ID")

        # Separate valid and rejected records
        if reasons:

            rejected_records.append({
                "order_id": order_id,
                "rejection_reason": "; ".join(reasons)
            })

        else:

            net_sales = gross_amount - discount

            valid_records.append({
                "order_id": order_id,
                "order_date": order_date,
                "customer_id": row["customer_id"],
                "product_id": row["product_id"],
                "store_id": row["store_id"],
                "quantity": quantity,
                "unit_price": unit_price,
                "discount": discount,
                "gross_amount": gross_amount,
                "net_sales": net_sales
            })

    # ------------------------------------------------------
    # 6. CREATE VALIDATION REPORTS
    # ------------------------------------------------------

    valid_df = pd.DataFrame(valid_records)

    rejected_df = pd.DataFrame(
        rejected_records,
        columns=["order_id", "rejection_reason"]
    )

    valid_df.to_csv(
        REPORT_FOLDER / "batch2_valid_sales.csv",
        index=False
    )

    rejected_df.to_csv(
        REPORT_FOLDER / "batch2_rejected_sales.csv",
        index=False
    )

    print("\n===== BATCH 2 VALIDATION =====")
    print("Source Records:", len(sales))
    print("Valid Records:", len(valid_df))
    print("Rejected Records:", len(rejected_df))

    # ------------------------------------------------------
    # 7. INCREMENTAL DATABASE LOADING
    # ------------------------------------------------------

    # No start_transaction() call is needed here.
    # MySQL Connector starts a transaction automatically.

    loaded_count = 0

    for _, row in valid_df.iterrows():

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
            float(row["unit_price"]),
            float(row["discount"]),
            float(row["gross_amount"]),
            float(row["net_sales"])
        ))

        loaded_count += 1

    # Commit all new records together
    connection.commit()

    # ------------------------------------------------------
    # 8. DISPLAY FINAL RESULTS
    # ------------------------------------------------------

    print("\n===== INCREMENTAL LOAD RESULT =====")
    print("New Records Loaded:", loaded_count)
    print("Rejected Records:", len(rejected_df))
    print("Incremental loading completed successfully!")

    if not rejected_df.empty:
        print("\n===== REJECTED RECORD DETAILS =====")
        print(rejected_df.to_string(index=False))

except Exception as error:

    # Roll back incomplete database operations
    if connection and connection.is_connected():
        connection.rollback()

    print("\nIncremental loading failed:", error)

finally:

    # Close database connection
    if connection and connection.is_connected():
        cursor.close()
        connection.close()

    print("\nDatabase connection closed.")
