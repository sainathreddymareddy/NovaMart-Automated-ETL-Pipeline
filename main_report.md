# Main ETL Pipeline Report

## Objective
The objective of the main ETL program is to extract source data and perform initial data profiling.

## Implementation
We developed `main.py` using Python and Pandas to read four CSV files:
- Sales Orders
- Customers
- Products
- Stores

The program analyses:
- Total number of records
- Column names
- Data types
- Missing values
- Duplicate records
- Sample records

It also generates a source profiling report.

## Result
The program successfully extracted and profiled all four source datasets.

The initial source data contained:
- 100 Sales Orders
- 60 Customers
- 50 Products
- 50 Stores

The profiling summary was saved in `reports/source_profile_summary.csv`.