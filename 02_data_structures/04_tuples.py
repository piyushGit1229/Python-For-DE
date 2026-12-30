# ==========================================
# CHAPTER 02 - 04: TUPLES (AND SETS)
# ==========================================
# Quick Revision:
# - Tuples () are IMMUTABLE ordered sequences (cannot change items).
# - Sets {} store UNIQUE unordered items (no duplicates allowed).


# ------------------------------------------
# 1. Tuples Basics
# ------------------------------------------
tp = (3, 2, 1)
print("Tuple:", tp)
print("First item:", tp[0])
print("sorted(tp):", sorted(tp))     # returns a NEW list: [1, 2, 3]
print("min:", min(tp), "| max:", max(tp), "| sum:", sum(tp))

# Single-element tuple NEEDS a trailing comma!
one = (5,)
not_a_tuple = (5)
print("type((5,)):", type(one), "| type((5)):", type(not_a_tuple))

# Tuple unpacking
person = ("Piyush", 21, "Mohali")
name, age, city = person
print(f"Unpacked -> {name}, {age}, {city}")

# tp[1] = 1000   # ERROR! Tuples are immutable.
# Workaround to modify: tuple -> list -> modify -> tuple
temp = list(tp)
temp[1] = 1000
new_tp = tuple(temp)
print("Modified via list:", temp)
print("Back to tuple    :", new_tp)


# ------------------------------------------
# 2. Sets Basics (Bonus Revision)
# ------------------------------------------
print("\n--- Sets ---")
nums = {1, 2, 2, 3, 4, 4}            # duplicates removed automatically
print("Unique set:", nums)           # {1, 2, 3, 4}

nums.add(5)
nums.discard(2)                      # removes 2 (no error if missing)
print("After add/discard:", nums)

a = {1, 2, 3}
b = {3, 4, 5}
print("Union (a | b)       :", a | b)   # {1, 2, 3, 4, 5}
print("Intersection (a & b):", a & b)   # {3}
print("Difference (a - b)  :", a - b)   # {1, 2}
