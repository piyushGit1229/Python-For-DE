# ==========================================
# CHAPTER 02 - 01: STRINGS
# ==========================================
# Quick Revision:
# - Strings are IMMUTABLE (you CANNOT change a single letter in place).
# - Indexing starts at 0; negative indexing starts at -1 (last char).
# - Slicing syntax: s[start : stop : step] (stop is NOT included).


# ------------------------------------------
# 1. Indexing & Looping
# ------------------------------------------
name = "Piyush"
print("Length:", len(name))            # 6
print("First char:", name[0])          # P
print("Last char:", name[-1])          # h  (same as name[len(name) - 1])

# Loop through each character
for ch in name:
    print(ch)


# ------------------------------------------
# 2. Slicing & Immutability
# ------------------------------------------
print("\n--- Slicing ---")
s = "Piyush verma"
print(s[0:6])       # Piyush
print(s[7:])        # verma
print(s[:6])        # Piyush
print(s[::2])       # Pys em (every 2nd char)
print(s[::-1])      # amrev hsuyiP (reverse a string!)

# s[0] = "S"        # ERROR! Strings are immutable.
new_s = "S" + s[1:] # Make a NEW string instead
print("Original:", s)       # Piyush verma
print("New     :", new_s)   # Siyush verma


# ------------------------------------------
# 3. Common String Methods
# ------------------------------------------
print("\n--- String Methods ---")
word = "  piyush verma  "
print(word.strip())                  # "piyush verma" (removes extra spaces)
print(word.upper())                  # "  PIYUSH VERMA  "
print(word.lower())                  # "  piyush verma  "
print(word.title())                  # "  Piyush Verma  "
print(word.replace("piyush", "amit"))# "  amit verma  "
print(word.find("y"))                # 4  (returns -1 if not found)
print(word.count("a"))               # 1
print("piyush".startswith("pi"))     # True
print("piyush".endswith("sh"))       # True

# split() -> string to list | join() -> list to string
parts = "apple,banana,mango".split(",")
print("split:", parts)               # ['apple', 'banana', 'mango']
print("join :", " - ".join(parts))   # "apple - banana - mango"


# ------------------------------------------
# 4. Find Index of a Letter (Manual Loop)
# ------------------------------------------
# Note: Use return inside the if so we stop as soon as we find it.
# (Bug in old notes: it printed -1 even when the letter was found.)
print("\n--- Find Index ---")
text = "Piyush"
target = "y"
found = -1

for i in range(len(text)):
    if text[i] == target:
        found = i
        break

print(f"Index of '{target}' in '{text}':", found)   # 2


# ------------------------------------------
# 5. Common Letters in Two Words
# ------------------------------------------
print("\n--- Common Letters ---")
word1 = "a"
word2 = "banana"
for letter in word1:
    if letter in word2:
        print("Common letter:", letter)   # a


# ------------------------------------------
# 6. Check if Two Words are Reverse of Each Other
# ------------------------------------------
print("\n--- Reverse / Palindrome Check ---")
# Easy Python way using slicing:
w1 = "pots"
w2 = "stop"
print("Using slicing:", w1 == w2[::-1])   # True

# Two-pointer way (good for interviews):
def is_reverse(word1, word2):
    if len(word1) != len(word2):
        return False

    i = 0
    j = len(word2) - 1
    while j >= 0:
        if word1[i] != word2[j]:
            return False
        i = i + 1
        j = j - 1
    return True

print("pots & stop :", is_reverse("pots", "stop"))     # True
print("naman & xaman:", is_reverse("naman", "xaman"))  # False
print("Palindrome 'madam':", "madam" == "madam"[::-1]) # True
