# ==========================================
# CHAPTER 02 - 03: DICTIONARIES
# ==========================================
# Quick Revision:
# - Dictionaries store key : value pairs (fast lookup).
# - Keys must be unique and immutable (str, int, tuple).
# - Use d.get("key", default) instead of d["key"] to avoid KeyError!
# - Common methods: get, update, pop, keys, values, items.


# ------------------------------------------
# 1. Create & Access Values
# ------------------------------------------
languages = {
    "India": "Hindi",
    "England": "English",
    "Spain": "Spanish",
    "Portugal": "Portuguese",
}

print("Total items:", len(languages))
if "England" in languages:
    print("England speaks:", languages["England"])

# Safe lookup (does NOT crash if key is missing)
print("Germany speaks:", languages.get("Germany", "Not listed"))


# ------------------------------------------
# 2. Add, Update & Remove
# ------------------------------------------
print("\n--- Update & Remove ---")
employee = {"name": "Amit", "salary": 50000}
employee["department"] = "SDE1"                  # add new key
employee.update({"salary": 100000, "city": "Delhi"})  # update + add multiple
print("Employee:", employee)

student = {"name": "Piyush", "age": 21, "city": "Mohali"}
removed_age = student.pop("age")                 # removes key & returns value
print("Removed age:", removed_age)
print("Remaining:", student)


# ------------------------------------------
# 3. Looping Through a Dictionary
# ------------------------------------------
print("\n--- Looping ---")
print("Keys  :", list(student.keys()))
print("Values:", list(student.values()))

for key, value in student.items():
    print(key, ":", value)


# ------------------------------------------
# 4. Character Frequency Counter (Histogram)
# ------------------------------------------
print("\n--- Histogram (Frequency Count) ---")
text = "Parrot"
counts = {}

for ch in text:
    # if ch is not in dict yet, get(ch, 0) returns 0
    counts[ch] = counts.get(ch, 0) + 1

print("Raw histogram:", counts)      # {'P': 1, 'a': 1, 'r': 2, 'o': 1, 't': 1}

print("Sorted histogram:")
for ch in sorted(counts):
    print(ch, ":", counts[ch])
