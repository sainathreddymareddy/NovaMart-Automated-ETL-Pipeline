
import mysql.connector
import getpass

print("\n===== SECTION M: POST-LOAD VERIFICATION =====")

password = getpass.getpass("Enter MySQL password: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="NovaMart_ETL_DB"
)

cursor = connection.cursor()

# 1. Check total loaded sales records
cursor.execute("SELECT COUNT(*) FROM sales")
total_records = cursor.fetchone()[0]

# 2. Check unique order IDs
cursor.execute("SELECT COUNT(DISTINCT order_id) FROM sales")
unique_records = cursor.fetchone()[0]

# 3. Check duplicate order IDs
cursor.execute("""
    SELECT order_id, COUNT(*)
    FROM sales
    GROUP BY order_id
    HAVING COUNT(*) > 1
""")
duplicates = cursor.fetchall()

# 4. Check records with invalid quantity
cursor.execute("""
    SELECT COUNT(*)
    FROM sales
    WHERE quantity <= 0
""")
invalid_quantity = cursor.fetchone()[0]

# 5. Check records with negative prices
cursor.execute("""
    SELECT COUNT(*)
    FROM sales
    WHERE unit_price < 0
""")
invalid_price = cursor.fetchone()[0]

print("\n===== VERIFICATION RESULTS =====")
print("Total Loaded Records:", total_records)
print("Unique Order IDs:", unique_records)
print("Duplicate Order IDs:", len(duplicates))
print("Invalid Quantity Records:", invalid_quantity)
print("Invalid Price Records:", invalid_price)

if total_records == unique_records and not duplicates:
    print("\nUniqueness Check: PASSED")
else:
    print("\nUniqueness Check: FAILED")

if invalid_quantity == 0 and invalid_price == 0:
    print("Business Rule Check: PASSED")
else:
    print("Business Rule Check: FAILED")

if total_records == 102:
    print("Expected Record Count Check: PASSED")
else:
    print("Expected Record Count Check: CHECK REQUIRED")

print("\nPost-load verification completed!")

cursor.close()
connection.close()

print("Database connection closed.")
