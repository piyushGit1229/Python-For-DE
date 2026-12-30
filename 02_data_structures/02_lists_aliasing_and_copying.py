# ==========================================
# CHAPTER 02 - 02: LISTS, ALIASING & COPYING
# ==========================================
# Quick Revision:
# - Lists are MUTABLE (you CAN change them in place), ordered, allow duplicates.
# - Common methods: append, extend, insert, pop, remove, sort, reverse.
# - sort() changes original list | sorted() returns a NEW sorted list.
# - Aliasing (b = a): both point to the SAME list.
# - Shallow copy (a.copy()): new outer list, inner nested lists STILL shared.
# - Deep copy (copy.deepcopy(a)): completely separate copy (even nested lists).

import copy


# ------------------------------------------
# 1. Basics, Mutability, Membership & Nesting
# ------------------------------------------
arr = [1, 2, 3, "piyush"]
arr[0] = "Surbhi"                    # allowed because lists are mutable
print("Mutated list:", arr)          # ['Surbhi', 2, 3, 'piyush']

cheeses = ["Cheddar", "Edam", "Gouda"]
print("Edam in cheeses:", "Edam" in cheeses)   # True
for cheese in cheeses:
    print(" ", cheese)

# Nested list (list inside a list)
nested = ["spam", 1, ["Brie", "Roquefort"], [10, 20, 30]]
print("Nested item:", nested[2][0])  # Brie


# ------------------------------------------
# 2. List Methods
# ------------------------------------------
print("\n--- List Methods ---")
letters = ["a", "b", "c"]
letters.append("d")                  # adds 1 item at the end
print("append:", letters)            # ['a', 'b', 'c', 'd']

letters.insert(1, "x")               # adds at index 1
print("insert:", letters)            # ['a', 'x', 'b', 'c', 'd']

t1 = ["a", "b", "c"]
t2 = ["d", "e", "f"]
t1.extend(t2)                        # adds all items from t2 into t1
print("extend:", t1)                 # ['a', 'b', 'c', 'd', 'e', 'f']

items = ["a", "b", "c"]
popped = items.pop(1)                # removes by index & RETURNS removed item
print("popped:", popped, "| list:", items)     # b | ['a', 'c']

removed = items.remove("c")          # removes by value & RETURNS None
print("removed:", removed, "| list:", items)   # None | ['a']

# Capitalize every word in a list
words = ["piyush", "kumar", "varma"]
capitalized = []
for w in words:
    capitalized.append(w.capitalize())
print("capitalized:", capitalized)   # ['Piyush', 'Kumar', 'Varma']

# Short version (list comprehension):
nums = [1, 2, 3, 4]
squares = [x * x for x in nums]
print("squares:", squares)           # [1, 4, 9, 16]


# ------------------------------------------
# 3. sort() vs sorted()
# ------------------------------------------
print("\n--- sort() vs sorted() ---")
arr = [5, 4, 3, 2, 1]
arr.sort(reverse=True)               # modifies original list in place
print("after sort(reverse=True):", arr)

# If you want original list unchanged, use sorted()
new_arr = sorted(arr)                # returns a NEW sorted list
print("sorted(arr):", new_arr)       # [1, 2, 3, 4, 5]
print("original arr:", arr)          # [5, 4, 3, 2, 1] (unchanged)


# ------------------------------------------
# 4. String <-> List Conversion
# ------------------------------------------
print("\n--- String <-> List ---")
s = "spam"
chars = list(s)                      # string -> list of characters
chars[0] = "P"
print("list(s):", chars)             # ['P', 'p', 'a', 'm']

raw = "  pining*f*or the fjords   "
print("split('*'):", raw.strip().split("*"))   # ['pining', 'f', 'or the fjords']


# ------------------------------------------
# 5. == vs is
# ------------------------------------------
print("\n--- == vs is ---")
# == checks VALUES | is checks SAME object in memory
x = [1, 2]
y = [1, 2]
print("x == y:", x == y)             # True  (same values)
print("x is y:", x is y)             # False (two different lists in memory)


# ------------------------------------------
# 6. Aliasing vs Shallow Copy vs Deep Copy
# ------------------------------------------
print("\n--- Aliasing ---")
a = [10, 20, 30]
b = a                                # NOT a copy! Both point to same list
a[1] = 90
print("a:", a)                       # [10, 90, 30]
print("b:", b)                       # [10, 90, 30] (b ALSO changed!)

print("\n--- Shallow Copy (flat list) ---")
a = [10, 20, 30]
b = a.copy()                         # makes a new outer list
b[1] = 2
print("a:", a)                       # [10, 20, 30] (safe!)
print("b:", b)                       # [10, 2, 30]

print("\n--- Shallow Copy vs Deep Copy (nested list) ---")
nested_orig = [[1, 2], [3, 4]]
shallow = copy.copy(nested_orig)     # outer list copied, INNER lists shared!
deep = copy.deepcopy(nested_orig)    # outer AND inner lists copied!

nested_orig[0][0] = 999
print("original:", nested_orig)      # [[999, 2], [3, 4]]
print("shallow :", shallow)          # [[999, 2], [3, 4]] (inner changed!)
print("deep    :", deep)             # [[1, 2], [3, 4]]   (completely safe!)
