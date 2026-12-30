# ==========================================
# CHAPTER 04 - 01: CSV FILE HANDLING
# ==========================================
# Run from main project folder: Cloud_Data_Engineering
#
# Quick Revision:
# - csv.reader(file)     -> reads each row as a list  ['1', 'Rahul', '50000']
# - csv.DictReader(file) -> reads each row as a dict  {'id': '1', 'name': 'Rahul', ...}
# - csv.writer(file)     -> writes rows from lists
# - csv.DictWriter(file) -> writes rows from dictionaries
# - Always use newline="" when opening CSV files on Windows (avoids blank lines).
# - Always use .strip() to remove extra spaces around values.

import csv


# ------------------------------------------
# 1. Read CSV using csv.reader (as lists)
# ------------------------------------------
print("--- 1. csv.reader ---")
with open("data/employee.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)


# ------------------------------------------
# 2. Read CSV using csv.DictReader (as dicts)
# ------------------------------------------
print("\n--- 2. csv.DictReader ---")
with open("data/employee.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        emp_id = row["id"].strip()
        name = row["name"].strip()
        salary = row["salary"].strip()
        print(f"ID={emp_id} | Name={name or '<MISSING>'} | Salary={salary}")


# ------------------------------------------
# 3. Write CSV using csv.writer
# ------------------------------------------
print("\n--- 3. csv.writer ---")
rows = [
    ["id", "name", "department", "salary"],
    [101, "Honu", "SDE1", 12345],
    [102, "Baki", "SDE2", 1000],
    [103, "Pyxis", "QA", 30000],
]

with open("data/employee_writer_demo.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print("Wrote rows to data/employee_writer_demo.csv")
