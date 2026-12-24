
import mysql.connector
import getpass
import pandas as pd

print("\n===== SECTION L: PIPELINE RUN SUMMARY =====")

password = getpass.getpass("Enter MySQL password: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="NovaMart_ETL_DB"
)

cursor = connection.cursor()

# Retrieve ETL execution details from the run log table
cursor.execute("""
    SELECT *
    FROM etl_run_log
    ORDER BY run_id DESC
""")

records = cursor.fetchall()

# Get column names dynamically
columns = [column[0] for column in cursor.description]

# Convert database records into a DataFrame
summary = pd.DataFrame(records, columns=columns)

if summary.empty:
    print("No ETL run records found.")
else:
    print("\n===== ETL RUN DETAILS =====")
    print(summary.to_string(index=False))

    # Save the pipeline run summary
    summary.to_csv(
        "reports/pipeline_run_summary.csv",
        index=False
    )

    print("\n===== RUN SUMMARY =====")
    print("Total ETL Runs:", len(summary))
    print("Latest Run ID:", summary.iloc[0]["run_id"])
    print("Latest Run Status:", summary.iloc[0]["status"])

    print("\nPipeline run summary saved successfully!")

cursor.close()
connection.close()

print("Database connection closed.")
