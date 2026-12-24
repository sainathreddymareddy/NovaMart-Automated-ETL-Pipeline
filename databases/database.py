# ==========================================================
# SECTION D: CREATE THE DATA WAREHOUSE
# Project: NovaMart Automated ETL Pipeline
# Purpose: Connect to MySQL and create database tables
# ==========================================================

import mysql.connector
from getpass import getpass

# MySQL connection details
DB_HOST = "localhost"
DB_USER = "root"

# Ask for MySQL password securely
DB_PASSWORD = getpass("Enter MySQL root password: ")

try:
    # Connect to MySQL server
    connection = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD
    )

    cursor = connection.cursor()

    print("MySQL connection successful!")

    # Create the NovaMart database
    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS NovaMart_ETL_DB"
    )

    # Select the database
    cursor.execute("USE NovaMart_ETL_DB")

    print("Database created successfully!")

    # Create customer table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id VARCHAR(20) PRIMARY KEY,
            customer_name VARCHAR(100),
            email VARCHAR(150),
            city VARCHAR(50),
            registration_date DATE
        )
    """)

    # Create product table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id VARCHAR(20) PRIMARY KEY,
            product_name VARCHAR(100),
            category VARCHAR(100),
            standard_price DECIMAL(10,2),
            active_flag CHAR(1)
        )
    """)

    # Create store table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stores (
            store_id VARCHAR(20) PRIMARY KEY,
            store_name VARCHAR(100),
            city VARCHAR(50),
            region VARCHAR(50)
        )
    """)

    # Create sales table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            order_id VARCHAR(20) PRIMARY KEY,
            order_date DATE,
            customer_id VARCHAR(20),
            product_id VARCHAR(20),
            store_id VARCHAR(20),
            quantity INT,
            unit_price DECIMAL(10,2),
            discount DECIMAL(10,2),
            gross_amount DECIMAL(12,2),
            net_sales DECIMAL(12,2),

            FOREIGN KEY (customer_id)
                REFERENCES customers(customer_id),

            FOREIGN KEY (product_id)
                REFERENCES products(product_id),

            FOREIGN KEY (store_id)
                REFERENCES stores(store_id)
        )
    """)

    # Create ETL run log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS etl_run_log (
            run_id INT AUTO_INCREMENT PRIMARY KEY,
            batch_name VARCHAR(100),
            status VARCHAR(30),
            start_time DATETIME,
            end_time DATETIME,
            source_count INT DEFAULT 0,
            valid_count INT DEFAULT 0,
            rejected_count INT DEFAULT 0,
            loaded_count INT DEFAULT 0,
            error_details TEXT
        )
    """)

    # Create rejected records table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rejected_records (
            reject_id INT AUTO_INCREMENT PRIMARY KEY,
            order_id VARCHAR(20),
            rejection_reason TEXT,
            rejected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Display all created tables
    cursor.execute("SHOW TABLES")

    print("\n===== SECTION D: CREATED TABLES =====")

    for table in cursor.fetchall():
        print(table[0])

    print("\nAll six tables created successfully!")

except mysql.connector.Error as error:
    print("Database Error:", error)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("\nMySQL connection closed.")