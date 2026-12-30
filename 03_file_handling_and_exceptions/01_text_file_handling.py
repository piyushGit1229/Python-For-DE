# ==========================================
# CHAPTER 03 - 01: TEXT FILE HANDLING & OS
# ==========================================
# Run from main project folder: Cloud_Data_Engineering
#
# Quick Revision:
# - File modes:
#     "r" -> read (default)
#     "w" -> write (creates file or OVERWRITES existing content)
#     "a" -> append (adds at the end without deleting old content)
# - Always use `with open(...) as file:` because it closes the file automatically.

import os


# ------------------------------------------
# 1. Old Manual Way (for revision)
# ------------------------------------------
# file = open("data/output.txt", "w")
# file.write("Hi my name is Piyush")
# file.close()   # must close manually!


# ------------------------------------------
# 2. Write Mode ("w") & Append Mode ("a")
# ------------------------------------------
employees = [
    "104 , Shaaz , 40000\n",
    "105 , Amit , 90000\n",
    "106 , Virat , 100000\n",
    "107 , Dhoni , 200000\n",
]

# "w" overwrites the file
with open("data/file_handling_demo.txt", "w", encoding="utf-8") as file:
    file.writelines(employees)

# "a" adds at the end without erasing previous lines
with open("data/file_handling_demo.txt", "a", encoding="utf-8") as file:
    file.write("108 , Shane , 80000\n")
    file.write(str(52) + "\n")   # write() accepts strings only!

print("Wrote and appended data/file_handling_demo.txt")


# ------------------------------------------
# 3. Reading a File (3 Common Ways)
# ------------------------------------------
print("\n--- Read line by line (best for big files) ---")
with open("data/file_handling.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())   # strip() removes trailing \n

print("\n--- Read entire file as one string: read() ---")
with open("data/file_handling_demo.txt", "r", encoding="utf-8") as file:
    data = file.read()
    print(data)

print("--- Read all lines into a list: readlines() ---")
with open("data/file_handling.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    print(lines)


# ------------------------------------------
# 4. os Module Basics
# ------------------------------------------
print("\n--- os Module ---")
cwd = os.getcwd()                                   # current folder
print("Current folder:", cwd)
print("Absolute path :", os.path.abspath("data/file_handling.txt"))
print("File exists?  :", os.path.exists("data/file_handling.txt"))
print("Files in data/:", sorted(os.listdir("data")))
