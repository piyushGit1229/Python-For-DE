# ==========================================
# CHAPTER 04 - 03: PANDAS CHUNKS & DATETIME
# ==========================================
# Run from main project folder: Cloud_Data_Engineering
#
# Quick Revision:
# - Use pd.read_csv(file, chunksize=N) for HUGE CSV files that don't fit in RAM.
# - Each chunk is a small pandas DataFrame.
# - date.today() gives only date | datetime.now() gives date + time.
# - strftime() formats a date/time into a nice string.

from datetime import date, datetime
import pandas as pd


# ------------------------------------------
# 1. Reading CSV in Chunks
# ------------------------------------------
print("--- 1. Pandas Chunking ---")
chunk_no = 1
for chunk in pd.read_csv("data/employee.csv", chunksize=3):  # use 100000 for huge files
    print(f"Chunk {chunk_no}:")
    print(chunk)
    print()
    chunk_no = chunk_no + 1


# ------------------------------------------
# 2. Date & Datetime Basics
# ------------------------------------------
print("--- 2. Date & Datetime ---")
today = date.today()
now = datetime.now()

print("Today's date :", today)
print("Current time :", now)
print("Year / Month / Day:", today.year, "/", today.month, "/", today.day)
print("Formatted    :", now.strftime("%Y-%m-%d %H:%M:%S"))
print("Readable     :", now.strftime("%d %B %Y, %I:%M %p"))
