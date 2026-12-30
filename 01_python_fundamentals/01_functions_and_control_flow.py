# ==========================================
# CHAPTER 01 - 01: PYTHON BASICS & CONTROL FLOW
# ==========================================
# Quick Revision:
# - Variables store data (no need to write type like int/str).
# - if / elif / else makes decisions.
# - for loop repeats a fixed number of times or over items.
# - while loop repeats until a condition becomes False.
# - break stops a loop early; continue skips the current step.
# - def creates a reusable function.


# ------------------------------------------
# 1. Print, Variables & Basic Data Types
# ------------------------------------------
print("hello world")

name = "Piyush"       # str (string / text)
age = 21              # int (whole number)
height = 5.9          # float (decimal number)
is_student = True     # bool (True or False)

print("Name:", name)
print("Age:", age, "| Type:", type(age))
print(f"My name is {name} and I am {age} years old")  # f-string

# input() always returns a string (commented so file runs directly)
# user_name = input("What is your name? ")
# user_age = int(input("Enter your age: "))   # convert str -> int
# print("Hello", user_name, "Age:", user_age)


# ------------------------------------------
# 2. Operators (Quick Check)
# ------------------------------------------
print("\n--- Operators ---")
print(10 + 3)     # 13  (addition)
print(10 - 3)     # 7   (subtraction)
print(10 * 3)     # 30  (multiplication)
print(10 / 3)     # 3.333... (float division)
print(10 // 3)    # 3   (floor / whole division)
print(10 % 3)     # 1   (remainder)
print(2 ** 3)     # 8   (power)

# Comparison: ==, !=, >, <, >=, <=
# Logical   : and, or, not
print(age >= 18 and is_student)   # True


# ------------------------------------------
# 3. Conditionals (if / elif / else)
# ------------------------------------------
print("\n--- if / elif / else ---")
marks = 78

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
else:
    print("Grade C")
# Output: Grade B

age = 12
if age >= 18:
    print("You can vote")
else:
    print("You can't vote")
# Output: You can't vote


# ------------------------------------------
# 4. for Loop & range()
# ------------------------------------------
print("\n--- for loop ---")
# range(5) -> 0, 1, 2, 3, 4 (stops BEFORE 5)
for i in range(1, 6):
    print(i)
# Output: 1 2 3 4 5


# ------------------------------------------
# 5. while Loop, break & continue
# ------------------------------------------
print("\n--- while loop with break ---")
n = 5
while n > 0:
    if n == 3:
        print("Breaking at 3")
        break          # stops the entire loop
    print(n)
    n = n - 1
# Output: 5, 4, Breaking at 3

print("\n--- continue example ---")
for i in range(1, 6):
    if i == 3:
        continue       # skips 3 and moves to 4
    print(i)
# Output: 1, 2, 4, 5


# ------------------------------------------
# 6. Basic Functions (def)
# ------------------------------------------
print("\n--- Functions ---")

# Function with no parameter
def print_name():
    print("My name is Piyush")

print_name()

# Function with parameter
def print_length(x):
    print("Length:", len(x))

print_length("Monty")    # Output: Length: 5

# Function that returns a value
def add(a, b):
    return a + b

total = add(10, 20)
print("Sum:", total)     # Output: Sum: 30

# Function with default parameter
def greet(person="Friend"):
    print("Hello", person)

greet()                  # Output: Hello Friend
greet("Surbhi")          # Output: Hello Surbhi
