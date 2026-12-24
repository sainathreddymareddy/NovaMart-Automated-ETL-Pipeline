# NovaMart – Automated ETL Pipeline

## 1. Project Overview

The **NovaMart Automated ETL Pipeline** is a data engineering project designed to extract, validate, transform, load, and monitor retail business data.

The project processes sales orders, customer information, product details, and store information using Python, Pandas, and MySQL.

The main objective is to build a reliable and reusable ETL pipeline that maintains data quality, prevents duplicate records, supports incremental loading, and verifies the final data stored in the warehouse.

## 2. Project Objectives

- Extract data from multiple CSV files.
- Profile source datasets and identify data-quality issues.
- Validate records using business rules.
- Separate valid and rejected records.
- Clean, standardise, and transform data.
- Store processed data in a MySQL data warehouse.
- Support incremental data loading.
- Maintain ETL execution information.
- Generate data-quality and reconciliation reports.
- Handle failures using transaction rollback and recovery.
- Verify the final loaded records.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL development |
| Pandas | Data processing and transformation |
| MySQL | Data warehouse |
| MySQL Connector | Python–MySQL connectivity |
| JSON | Pipeline configuration |
| VS Code | Development environment |
| Git and GitHub | Version control |

## 4. Project Architecture

The pipeline follows an Extract, Transform, Load (ETL) architecture.

### Architecture Diagram

```mermaid
flowchart TD
    A["SOURCE DATA"]
    A1["Sales Orders CSV"]
    A2["Customers CSV"]
    A3["Products CSV"]
    A4["Stores CSV"]

    B["DATA EXTRACTION<br/>Python + Pandas"]
    C["DATA PROFILING<br/>Rows, Columns, Types,<br/>Nulls and Duplicates"]
    D["DATA VALIDATION<br/>Business Rules and<br/>Reference Checks"]

    E["VALID RECORDS"]
    F["REJECTED RECORDS<br/>Rejection Reasons"]

    G["DATA TRANSFORMATION<br/>Cleaning, Standardisation,<br/>Enrichment and Calculations"]

    H["ETL LOAD MANAGEMENT<br/>Full Load and Incremental Load"]

    I[("MYSQL DATA WAREHOUSE")]
    I1["Customers"]
    I2["Products"]
    I3["Stores"]
    I4["Sales"]
    I5["ETL Run Log"]
    I6["Rejected Records"]

    J["RECONCILIATION<br/>Source vs Valid vs Rejected vs Loaded"]
    K["DATA QUALITY SCORECARD"]
    L["POST-LOAD VERIFICATION"]
    M["PIPELINE RUN SUMMARY"]
    N["FAILURE RECOVERY<br/>Transaction Rollback and Re-run"]
    O["FINAL REPORTS"]

    P["JSON CONFIGURATION<br/>Reusable Pipeline Functions"]

    A1 --> B
    A2 --> B
    A3 --> B
    A4 --> B
    B --> C
    C --> D
    D --> E
    D --> F
    E --> G
    G --> H
    H --> I

    I --- I1
    I --- I2
    I --- I3
    I --- I4
    I --- I5
    I --- I6

    I --> J
    J --> K
    I --> L
    I --> M
    H --> N
    N --> H

    K --> O
    L --> O
    M --> O
    F --> O

    P -.-> B
    P -.-> D
    P -.-> G
    P -.-> H
```

### Architecture Explanation

1. **Source Data:** Four CSV files provide sales, customer, product, and store information.
2. **Extraction:** Python and Pandas read the source datasets.
3. **Profiling:** The pipeline analyses records, columns, data types, missing values, and duplicates.
4. **Validation:** Business rules identify invalid records and separate them from valid records.
5. **Transformation:** Valid records are cleaned, standardised, enriched, and used to calculate sales values.
6. **Loading:** Processed records are stored in the MySQL data warehouse.
7. **Monitoring:** Reconciliation, scorecards, run summaries, and verification check the pipeline results.
8. **Recovery:** Database transactions and rollback help protect data during failed operations.
9. **Configuration:** JSON settings and reusable functions improve maintainability.

## 5. ETL Pipeline Implementation

### A. Data Extraction and Profiling

- Read four CSV source datasets using Pandas.
- Display record counts, column names, data types, null values, and duplicates.
- Generate a source profiling report.

Output: `source_profile_summary.csv`

### B. Data Validation and Quarantine

- Check required fields.
- Validate quantity, price, discount, and order date.
- Verify customer, product, and store references.
- Detect duplicate order IDs.
- Separate valid and rejected records with rejection reasons.

Outputs:
- `valid_sales.csv`
- `rejected_sales.csv`

### C. Data Transformation

- Clean and standardise text values.
- Convert dates and numeric columns.
- Calculate gross amount and net sales.
- Enrich sales records using customer, product, and store information.

Output: `transformed_sales.csv`

### D. Data Warehouse Creation

Created a MySQL database named `NovaMart_ETL_DB` with six tables:

1. customers
2. products
3. stores
4. sales
5. etl_run_log
6. rejected_records

### E. Data Loading and Run Control

- Load transformed sales and master data into MySQL.
- Record ETL execution details.
- Track source, valid, rejected, and loaded record counts.
- Maintain execution status.

### F. Data Reconciliation and Monitoring

Compare source, valid, rejected, and loaded record counts to confirm that records are properly accounted for.

### G. Failure Recovery

- Simulate a database loading failure.
- Use transaction rollback to protect existing data.
- Re-run the pipeline and verify the loaded records.

### H. Configurable Pipeline

Use `config/pipeline_config.json` to maintain database details, source paths, report paths, and pipeline settings.

### I. Reusable Pipeline

Develop reusable Python functions for extraction, transformation, validation, and saving processed data.

### J. Incremental Loading

Process a second batch of sales records and load only valid new order IDs.

### K. Data Quality Scorecard

Calculate completeness, validity, uniqueness, accuracy proxy, and consistency scores.

### L. Pipeline Run Summary

Retrieve ETL execution details from MySQL and generate a summary report.

### M. Post-Load Verification

Verify loaded record counts, unique order IDs, duplicate records, and business-rule compliance.

## 6. Project Results

The pipeline processed two batches of sales data.

| Metric | Result |
|---|---:|
| Batch 1 source records | 100 |
| Batch 1 valid records | 93 |
| Batch 1 rejected records | 7 |
| Batch 2 source records | 10 |
| Batch 2 valid records | 9 |
| Batch 2 rejected records | 1 |
| Total source records | 110 |
| Total valid records | 102 |
| Total rejected records | 8 |
| Final loaded sales records | 102 |

### Data Quality Scorecard

| Parameter | Score |
|---|---:|
| Completeness | 100% |
| Validity | 92.73% |
| Uniqueness | 99.09% |
| Accuracy (proxy) | 92.73% |
| Consistency | 100% |

**Note:** Accuracy is represented by the validation acceptance rate as a proxy, not by an independent comparison against verified real-world values.

### Post-Load Verification

| Verification | Result |
|---|---:|
| Total loaded records | 102 |
| Unique order IDs | 102 |
| Duplicate order IDs | 0 |
| Invalid quantity records | 0 |
| Invalid price records | 0 |

**Final Status:** All post-load verification checks passed.

## 7. Project Folder Structure

```text
NovaMart_Git_Workspace/
│
├── config/
│   └── pipeline_config.json
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   ├── stores.csv
│   ├── sales_orders.csv
│   └── sales_orders_batch2.csv
│
├── databases/
│   └── database.py
│
├── reports/
│   ├── source_profile_summary.csv
│   ├── valid_sales.csv
│   ├── rejected_sales.csv
│   ├── transformed_sales.csv
│   ├── reconciliation_report.csv
│   ├── reusable_customers.csv
│   ├── batch2_valid_sales.csv
│   ├── batch2_rejected_sales.csv
│   ├── data_quality_scorecard.csv
│   ├── pipeline_run_summary.csv
│   ├── config_loader_report.md
│   ├── main_report.md
│   ├── pipeline_utils_report.md
│   ├── scorecard_report.md
│   └── verification_report.md
│
├── config_loader.py
├── main.py
├── validation.py
├── transformation.py
├── loading.py
├── reconciliation.py
├── recovery.py
├── incremental_load.py
├── pipeline_utils.py
├── scorecard.py
├── run_summary.py
├── verification.py
├── .gitignore
└── README.md
```

## 8. Installation and Execution

### Prerequisites

- Python 3 installed.
- MySQL Server installed and running.
- VS Code installed.
- Required Python packages installed.

### Step 1: Clone the Repository

```bash
git clone https://github.com/sainathreddymareddy/NovaMart-Automated-ETL-Pipeline.git
cd NovaMart-Automated-ETL-Pipeline
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Packages

```bash
pip install pandas mysql-connector-python
```

### Step 4: Create the MySQL Database

Run:

```bash
python databases/database.py
```

Enter your MySQL credentials when prompted.

### Step 5: Execute the Pipeline

Run the Python modules in the required workflow order:

```bash
python main.py
python validation.py
python transformation.py
python loading.py
python reconciliation.py
python recovery.py
python config_loader.py
python pipeline_utils.py
python incremental_load.py
python scorecard.py
python run_summary.py
python verification.py
```

**Important:** Run the loading and incremental-loading modules according to the intended batch workflow. The initial loading script performs a controlled full reload of the first batch, while the incremental loader processes the second batch.

## 9. Key Benefits

- Automated data processing.
- Improved data quality.
- Detection and isolation of invalid records.
- Centralised MySQL data warehouse.
- Support for incremental data loading.
- Reusable and configurable pipeline components.
- Execution monitoring and reconciliation.
- Transaction-based failure recovery.
- Automated reporting and verification.

## 10. Conclusion

The NovaMart Automated ETL Pipeline demonstrates how retail business data can be extracted, validated, transformed, and loaded into a centralised MySQL data warehouse.

By integrating data-quality checks, incremental loading, configurable settings, reconciliation, monitoring, and post-load verification, the project provides a structured and reusable approach to data engineering.

The final pipeline successfully loaded 102 valid sales records and passed the post-load verification checks.

## 11. Future Enhancements

- Automate pipeline scheduling.
- Add a dashboard for data-quality monitoring.
- Implement more advanced logging and alert notifications.
- Improve accuracy measurement using trusted reference data.
- Add automated testing and continuous integration.
- Extend the pipeline to cloud data warehouse platforms.
