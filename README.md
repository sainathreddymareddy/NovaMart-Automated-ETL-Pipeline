# NovaMart – Automated ETL Pipeline Development and Troubleshooting

## Project Overview
This project focuses on developing and troubleshooting an Automated ETL Pipeline for NovaMart. It involves extracting data from multiple sources, performing data cleaning, validation, transformation, and loading data into a MySQL database.

## My Contribution
My assigned responsibilities were:
- SQL Checks – Minimum Queries to Demonstrate.
- Final Deliverables.

## Tasks Completed

1. Performed data quality checks using Python and Pandas.
2. Created and executed SQL validation queries.
3. Checked duplicate Sales IDs.
4. Verified ETL pipeline execution status using the audit table.
5. Calculated total sales, total revenue, and average sale value.
6. Identified the top 5 products based on revenue.
7. Generated sales summary reports by city.
8. Prepared the final Jupyter Notebook and project documentation.

## SQL Results

| Validation | Result |
|---|---|
| Total Sales | 10 |
| Total Revenue | ₹4,77,500 |
| Average Sale Value | ₹47,750 |
| Duplicate Sales IDs | 0 |
| Successful ETL Runs | 1 |
| Top Revenue Product | Laptop |
| Highest Revenue City | Delhi |

## Tools and Technologies
- Python
- Pandas
- Jupyter Notebook
- MySQL
- SQL
- GitHub

## Data Limitations
- Sales source data did not contain customer IDs, product IDs, store IDs, or order dates.
- Sales product names did not match the available product master.
- Therefore, product-category mapping and some reference validation checks could not be completed reliably.

## Challenges Faced
- Validating sales records using the available source columns.
- Checking duplicate records and maintaining data consistency.
- Verifying pipeline execution through SQL audit records.

## How Challenges Were Resolved
- Used SQL GROUP BY and HAVING queries to identify duplicate sales IDs.
- Used aggregate functions to calculate sales and revenue.
- Used the ETL audit table to verify pipeline execution status.

## Final Outcome
Successfully completed the assigned SQL validation checks, generated sales summary reports, verified ETL audit information, and prepared the final project documentation and notebook evidence.
