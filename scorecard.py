
# ==========================================================
# SECTION K: DATA QUALITY SCORECARD
# Project: NovaMart Automated ETL Pipeline
# Purpose: Measure the quality of sales data
# ==========================================================

import pandas as pd
from pathlib import Path

# ----------------------------------------------------------
# 1. PROJECT PATHS
# ----------------------------------------------------------

BASE_FOLDER = Path(__file__).parent
DATA_FOLDER = BASE_FOLDER / "data"
REPORT_FOLDER = BASE_FOLDER / "reports"

# ----------------------------------------------------------
# 2. READ DATASETS
# ----------------------------------------------------------

source = pd.read_csv(DATA_FOLDER / "sales_orders.csv")

valid = pd.read_csv(REPORT_FOLDER / "valid_sales.csv")

rejected = pd.read_csv(REPORT_FOLDER / "rejected_sales.csv")

batch2 = pd.read_csv(DATA_FOLDER / "sales_orders_batch2.csv")

batch2_valid = pd.read_csv(
    REPORT_FOLDER / "batch2_valid_sales.csv"
)

batch2_rejected = pd.read_csv(
    REPORT_FOLDER / "batch2_rejected_sales.csv"
)

# Combine validation results from both batches
all_valid = pd.concat(
    [valid, batch2_valid],
    ignore_index=True
)

all_rejected = pd.concat(
    [rejected, batch2_rejected],
    ignore_index=True
)

# Combine source records
all_source = pd.concat(
    [source, batch2],
    ignore_index=True
)

# ----------------------------------------------------------
# 3. CALCULATE QUALITY PARAMETERS
# ----------------------------------------------------------

total_records = len(all_source)

# Completeness: records without missing required values
required_columns = [
    "order_id", "order_date", "customer_id",
    "product_id", "quantity", "unit_price",
    "discount", "store_id"
]

complete_records = all_source[required_columns].notna().all(axis=1).sum()

completeness = (complete_records / total_records) * 100

# Validity: percentage of records accepted by validation
validity = (len(all_valid) / total_records) * 100

# Uniqueness: percentage of unique order IDs
unique_records = all_source["order_id"].nunique()

uniqueness = (unique_records / total_records) * 100

# Accuracy: accepted records with valid master references
accuracy = validity

# Consistency: source records equal valid plus rejected
if total_records == len(all_valid) + len(all_rejected):
    consistency = 100
else:
    consistency = 0

# ----------------------------------------------------------
# 4. CREATE SCORECARD
# ----------------------------------------------------------

scorecard = pd.DataFrame({
    "Quality Parameter": [
        "Completeness",
        "Validity",
        "Uniqueness",
        "Accuracy",
        "Consistency"
    ],
    "Score (%)": [
        round(completeness, 2),
        round(validity, 2),
        round(uniqueness, 2),
        round(accuracy, 2),
        round(consistency, 2)
    ]
})

# ----------------------------------------------------------
# 5. DISPLAY SCORECARD
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("SECTION K: DATA QUALITY SCORECARD")
print("=" * 55)

print("\nTotal Source Records:", total_records)
print("Valid Records:", len(all_valid))
print("Rejected Records:", len(all_rejected))

print("\n===== QUALITY SCORES =====")
print(scorecard.to_string(index=False))

# ----------------------------------------------------------
# 6. SAVE SCORECARD REPORT
# ----------------------------------------------------------

scorecard.to_csv(
    REPORT_FOLDER / "data_quality_scorecard.csv",
    index=False
)

print("\nScorecard saved successfully!")
