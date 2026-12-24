#Extract and Profile.
import pandas as pd
from pathlib import Path

# Locate the data folder
DATA_FOLDER = Path(__file__).parent / "data"

# Read all four CSV files
sales = pd.read_csv(DATA_FOLDER / "sales_orders.csv")
customers = pd.read_csv(DATA_FOLDER / "customers.csv")
products = pd.read_csv(DATA_FOLDER / "products.csv")
stores = pd.read_csv(DATA_FOLDER / "stores.csv")

print("===== NOVAMART DATA EXTRACTION =====")

print("Sales Orders:", len(sales))
print("Customers:", len(customers))
print("Products:", len(products))
print("Stores:", len(stores))


# Store all datasets in one dictionary
datasets = {
    "Sales Orders": sales,
    "Customers": customers,
    "Products": products,
    "Stores": stores
}

print("\n===== SOURCE DATA PROFILING =====")

# Create an empty list for profiling results
profile_summary = []

for name, df in datasets.items():

    print("\n------------------------------")
    print("DATASET:", name)
    print("------------------------------")

    # 1. Display column names
    print("\nColumns:")
    print(df.columns.tolist())

    # 2. Display data types
    print("\nData Types:")
    print(df.dtypes)

    # 3. Display null counts
    print("\nNull Counts:")
    print(df.isnull().sum())

    # 4. Display duplicate row count
    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    # 5. Display first five records
    print("\nSample Records:")
    print(df.head())

    # Store profiling summary
    profile_summary.append({
        "dataset": name,
        "row_count": len(df),
        "column_count": len(df.columns),
        "null_count": int(df.isnull().sum().sum()),
        "duplicate_count": int(df.duplicated().sum())
    })

# Convert summary into DataFrame
profile_df = pd.DataFrame(profile_summary)

# Save profiling summary
profile_df.to_csv("reports/source_profile_summary.csv", index=False)

print("\n===== FINAL PROFILING SUMMARY =====")
print(profile_df)
print("\nProfiling report saved successfully!")

