
# ==========================================================
# SECTION B: VALIDATE AND QUARANTINE
# Project: NovaMart Automated ETL Pipeline
# Purpose: Validate sales records and quarantine invalid data
# ==========================================================

import pandas as pd
from pathlib import Path

# Locate project folders
BASE_FOLDER = Path(__file__).parent
DATA_FOLDER = BASE_FOLDER / "data"
REPORT_FOLDER = BASE_FOLDER / "reports"

# Read source datasets
sales = pd.read_csv(DATA_FOLDER / "sales_orders.csv")
customers = pd.read_csv(DATA_FOLDER / "customers.csv")
products = pd.read_csv(DATA_FOLDER / "products.csv")
stores = pd.read_csv(DATA_FOLDER / "stores.csv")

# Store valid and rejected records
valid_records = []
rejected_records = []

# Prepare master data ID lists
customer_ids = set(customers["customer_id"])
product_ids = set(products["product_id"])
store_ids = set(stores["store_id"])

# Track previously processed order IDs
seen_order_ids = set()

# Validate every sales record
for index, row in sales.iterrows():

    errors = []

    # Check mandatory fields
    required_fields = [
        "order_id", "order_date", "customer_id",
        "product_id", "quantity", "unit_price",
        "discount", "store_id"
    ]

    for field in required_fields:
        if pd.isna(row[field]) or str(row[field]).strip() == "":
            errors.append(f"Missing {field}")

    # Check duplicate order IDs
    order_id = str(row["order_id"]).strip()

    if order_id in seen_order_ids:
        errors.append("Duplicate order ID")
    else:
        seen_order_ids.add(order_id)

    # Validate quantity
    quantity = pd.to_numeric(row["quantity"], errors="coerce")

    if pd.isna(quantity) or quantity <= 0:
        errors.append("Invalid quantity")

    # Validate unit price
    price = pd.to_numeric(row["unit_price"], errors="coerce")

    if pd.isna(price) or price < 0:
        errors.append("Invalid unit price")

    # Validate discount
    discount = pd.to_numeric(row["discount"], errors="coerce")

    if pd.isna(discount) or discount < 0:
        errors.append("Invalid discount")
    elif not pd.isna(quantity) and not pd.isna(price):
        if discount > quantity * price:
            errors.append("Discount exceeds gross amount")

    # Validate order date
    if pd.isna(pd.to_datetime(row["order_date"], errors="coerce")):
        errors.append("Invalid order date")

    # Validate customer reference
    if row["customer_id"] not in customer_ids:
        errors.append("Invalid customer ID")

    # Validate product reference
    if row["product_id"] not in product_ids:
        errors.append("Invalid product ID")

    # Validate store reference
    if row["store_id"] not in store_ids:
        errors.append("Invalid store ID")

    # Separate valid and rejected records
    if errors:
        record = row.to_dict()
        record["rejection_reason"] = "; ".join(errors)
        rejected_records.append(record)
    else:
        valid_records.append(row.to_dict())

# Convert results into DataFrames
valid_df = pd.DataFrame(valid_records)
rejected_df = pd.DataFrame(rejected_records)

# Save validation reports
REPORT_FOLDER.mkdir(exist_ok=True)

valid_df.to_csv(REPORT_FOLDER / "valid_sales.csv", index=False)
rejected_df.to_csv(REPORT_FOLDER / "rejected_sales.csv", index=False)

# Display validation summary
print("\n" + "=" * 55)
print("SECTION B: VALIDATE AND QUARANTINE")
print("=" * 55)

print("Total Records:", len(sales))
print("Valid Records:", len(valid_df))
print("Rejected Records:", len(rejected_df))

print("\nRejection Details:")

if not rejected_df.empty:
    print(rejected_df[["order_id", "rejection_reason"]])
else:
    print("No rejected records found.")

print("\nValidation reports saved successfully!")
