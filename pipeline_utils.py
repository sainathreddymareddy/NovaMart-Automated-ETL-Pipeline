
# ==========================================================
# SECTION I: REUSABLE PIPELINE STRUCTURE
# Purpose: Create reusable ETL functions
# ==========================================================

import pandas as pd
from pathlib import Path

# Extract function
def extract_data(file_path):
    """Read data from a CSV file."""
    data = pd.read_csv(file_path)
    print(f"Extracted {len(data)} records from {file_path}")
    return data


# Transform function
def transform_data(data):
    """Clean and standardise column names and text."""
    data.columns = data.columns.str.strip().str.lower()

    # Remove extra spaces from text columns
    for column in data.select_dtypes(include="object").columns:
        data[column] = data[column].str.strip()

    print("Data transformation completed.")
    return data


# Validate function
def validate_data(data, required_columns):
    """Check whether required columns are available."""
    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    print("Data validation completed successfully.")
    return True


# Load function
def save_data(data, output_path):
    """Save processed data into a CSV file."""
    data.to_csv(output_path, index=False)
    print(f"Data saved successfully: {output_path}")


# Main reusable pipeline
def run_pipeline(input_file, output_file, required_columns):
    """Execute extraction, transformation, validation and saving."""

    data = extract_data(input_file)
    data = transform_data(data)
    validate_data(data, required_columns)
    save_data(data, output_file)

    print("\nReusable ETL pipeline completed successfully!")


# Run the pipeline when this file is executed directly
if __name__ == "__main__":

    BASE_FOLDER = Path(__file__).parent

    input_file = BASE_FOLDER / "data" / "customers.csv"
    output_file = BASE_FOLDER / "reports" / "reusable_customers.csv"

    required_columns = [
        "customer_id",
        "customer_name",
        "email",
        "city"
    ]

    run_pipeline(input_file, output_file, required_columns)
