# ==========================================
# CHAPTER 03 - 02: EXCEPTION HANDLING
# ==========================================
# Run from main project folder: Cloud_Data_Engineering
#
# Quick Revision:
# - try     -> code that might cause an error
# - except  -> runs when a specific error happens
# - else    -> runs ONLY if NO error happened in try
# - finally -> ALWAYS runs (error or no error)
# - Always catch specific errors first (FileNotFoundError, ValueError, etc.)
#   and keep `except Exception as e:` at the end as a fallback.


# ------------------------------------------
# 1. File Handling with try / except / else / finally
# ------------------------------------------
print("--- 1. Reading an existing file ---")
try:
    with open("data/file_handling.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission denied")
except Exception as e:
    print("Unexpected error:", e)
else:
    print("File read successful!")
finally:
    print("Done reading attempt.")


# ------------------------------------------
# 2. Missing File (triggers FileNotFoundError)
# ------------------------------------------
print("\n--- 2. Missing file ---")
try:
    with open("data/non_existent_file.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("Handled: File not found!")


# ------------------------------------------
# 3. ValueError & ZeroDivisionError
# ------------------------------------------
print("\n--- 3. Division example ---")
# Uncomment to try with live input:
# try:
#     num = int(input("Enter number: "))
#     result = 100 / num
# except ValueError:
#     print("Invalid input (please enter a number)")
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# else:
#     print("Result:", result)
# finally:
#     print("Program execution finished")

try:
    num = 0
    result = 100 / num
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Handled: Cannot divide by zero")
else:
    print("Result:", result)
finally:
    print("Finished division check.")


# ------------------------------------------
# 4. Custom Exception (raise)
# ------------------------------------------
print("\n--- 4. Custom Exception ---")

class InsufficientBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Insufficient account balance")
    return balance - amount

try:
    print(withdraw(100, 1000))
except InsufficientBalanceError as e:
    print("Error:", e)
