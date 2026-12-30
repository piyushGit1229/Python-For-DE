# ==========================================
# CHAPTER 04 - 02: JSON FILE HANDLING
# ==========================================
# Run from main project folder: Cloud_Data_Engineering
#
# Quick Revision:
# - json.load(file)        -> read JSON file into Python list/dict
# - json.dump(data, file)  -> write Python list/dict into JSON file
# - json.loads(text)       -> JSON string -> Python dict/list
# - json.dumps(data)       -> Python dict/list -> JSON string
#
# IMPORTANT BUG TO REMEMBER:
# Do NOT open a JSON file in "a" (append) mode and call json.dump()!
# It creates [...][...] which is INVALID JSON.
# Correct way: read existing list -> add new items -> overwrite with "w".

import json


# ------------------------------------------
# 1. Read JSON from a File
# ------------------------------------------
print("--- 1. Read JSON ---")
with open("data/employees.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("Total records:", len(data))
print("First record :", data[0])
print("First name   :", data[0].get("name"))
print("First salary :", data[0].get("salary"))


# ------------------------------------------
# 2. Safely Add New Records & Write JSON
# ------------------------------------------
print("\n--- 2. Add Records & Save Valid JSON ---")
new_employees = [
    {"id": 6, "name": "Malkhan"},
    {"id": 7, "name": "Tika"},
]

updated_data = data + new_employees

with open("data/employees_updated_demo.json", "w", encoding="utf-8") as file:
    json.dump(updated_data, file, indent=4)

print("Saved valid JSON with", len(updated_data), "records")


# ------------------------------------------
# 3. JSON String <-> Python Dict (loads / dumps)
# ------------------------------------------
print("\n--- 3. loads() and dumps() ---")
json_text = '{"name": "Piyush", "age": 21}'
person = json.loads(json_text)         # string -> dict
print("As dict  :", person, "| Name:", person["name"])

back_to_text = json.dumps(person)      # dict -> string
print("As string:", back_to_text)
