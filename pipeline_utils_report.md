# Reusable Pipeline Utilities Report

## Objective
The objective is to develop reusable ETL functions to reduce code duplication and improve maintainability.

## Implementation
We developed `pipeline_utils.py` with reusable functions:

1. `extract_data()` – Reads data from CSV files.
2. `transform_data()` – Cleans and standardises column names and text values.
3. `validate_data()` – Checks whether required columns are available.
4. `save_data()` – Saves processed data into CSV files.
5. `run_pipeline()` – Coordinates the ETL operations.

## Benefits
- Reduces repeated code.
- Makes the pipeline easier to maintain.
- Allows functions to be reused for different datasets.
- Improves code organisation.

## Result
The reusable pipeline successfully processed the customer dataset containing 60 records and saved the output as `reports/reusable_customers.csv`.