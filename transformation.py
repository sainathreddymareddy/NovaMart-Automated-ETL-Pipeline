# ==========================================================
# SECTION C: TRANSFORM AND STANDARDISE
# Project: NovaMart Automated ETL Pipeline
# Purpose: Clean data, standardise values and calculate sales
# ==========================================================

import pandas as pd
from pathlib import Path

# Locate project folders
BASE_FOLDER = Path(__file__).parent
DATA_FOLDER = BASE_FOLDER / "data"
REPORT_FOLDER = BASE_FOLDER / "reports"

# Read valid sales records from Section B
sales = pd.read_csv(REPORT_FOLDER / "valid_sales.csv")

# Read master datasets
customers = pd.read_csv(DATA_FOLDER / "customers.csv")
products = pd.read_csv(DATA_FOLDER / "products.csv")
stores = pd.read_csv(DATA_FOLDER / "stores.csv")

# 1. Standardise column names
sales.columns = sales.columns.str.strip().str.lower()

# 2. Clean text values
for df in [sales, customers, products, stores]:
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

# 3. Standardise city and category values
customers["city"] = customers["city"].str.title()
stores["city"] = stores["city"].str.title()
products["category"] = products["category"].str.title()

# 4. Convert data types
sales["order_date"] = pd.to_datetime(sales["order_date"])
sales["quantity"] = pd.to_numeric(sales["quantity"])
sales["unit_price"] = pd.to_numeric(sales["unit_price"])
sales["discount"] = pd.to_numeric(sales["discount"])

# 5. Calculate gross amount and net sales
sales["gross_amount"] = sales["quantity"] * sales["unit_price"]
sales["net_sales"] = sales["gross_amount"] - sales["discount"]

# 6. Join customer details
sales = sales.merge(customers, on="customer_id", how="left")

# 7. Join product details
sales = sales.merge(products, on="product_id", how="left")

# 8. Join store details
sales = sales.merge(stores, on="store_id", how="left")

# 9. Save transformed data
REPORT_FOLDER.mkdir(exist_ok=True)
sales.to_csv(REPORT_FOLDER / "transformed_sales.csv", index=False)

# 10. Display transformation summary
print("\n" + "=" * 55)
print("SECTION C: TRANSFORM AND STANDARDISE")
print("=" * 55)

print("Transformed Records:", len(sales))
print("Total Columns:", len(sales.columns))

print("\nCalculated Sales:")
print(sales[["order_id", "gross_amount", "net_sales"]].head())

print("\nFinal Transformed Sample:")
print(sales.head())

print("\nTransformed data saved successfully!")
print("\nTransformed data saved successfully!")
