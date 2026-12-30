# ==========================================
# CHAPTER 07 - MINI ETL PROJECT (SIMPLE)
# ==========================================
# Run from main project folder: Cloud_Data_Engineering
#
# ETL = Extract -> Transform -> Load
# Rules:
# 1. Read employees from data/employee.csv
# 2. Clean extra spaces around values
# 3. Skip rows with empty name
# 4. Skip rows with salary <= 40000 (or invalid salary)
# 5. Save valid employees into data/cleaned_employee.csv
#    (Don't write extra text lines inside the CSV — log the count instead!)

import csv
import logging

logging.basicConfig(
    filename="data/etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logging.info("ETL Pipeline started")

# ------------------------------------------
# STEP 1: EXTRACT (Read raw CSV)
# ------------------------------------------
raw_rows = []
with open("data/employee.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        raw_rows.append(row)

print("Extracted rows:", len(raw_rows))
logging.info(f"Extracted {len(raw_rows)} rows")


# ------------------------------------------
# STEP 2: TRANSFORM (Clean & Filter)
# ------------------------------------------
cleaned_rows = []

for row in raw_rows:
    emp_id = row["id"].strip()
    name = row["name"].strip()
    department = row["department"].strip()
    salary_text = row["salary"].strip()

    # Skip row if name is blank
    if not name:
        logging.warning(f"Skipping id={emp_id}: missing name")
        continue

    # Convert salary safely
    try:
        salary = int(salary_text)
    except ValueError:
        logging.warning(f"Skipping id={emp_id}: invalid salary '{salary_text}'")
        continue

    # Keep only salary > 40000
    if salary <= 40000:
        logging.info(f"Skipping {name}: salary {salary} <= 40000")
        continue

    cleaned_rows.append({
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary,
    })

print("Valid employees after cleaning:", len(cleaned_rows))
logging.info(f"Valid employees: {len(cleaned_rows)}")


# ------------------------------------------
# STEP 3: LOAD (Write clean CSV)
# ------------------------------------------
fields = ["id", "name", "department", "salary"]

with open("data/cleaned_employee.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(cleaned_rows)

logging.info("ETL Pipeline completed successfully!")
print("ETL Pipeline completed! Saved to data/cleaned_employee.csv")
