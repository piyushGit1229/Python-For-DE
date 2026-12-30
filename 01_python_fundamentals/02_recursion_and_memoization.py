# ==========================================
# CHAPTER 01 - 02: RECURSION & MEMOIZATION
# ==========================================
# Quick Revision:
# - Recursion = a function calling itself.
# - Every recursive function MUST have:
#     1. Base case      -> stops recursion (otherwise RecursionError!)
#     2. Recursive case -> calls itself with a smaller input.
# - Memoization = saving already calculated answers in a dictionary
#   so we don't repeat the same work again and again.


# ------------------------------------------
# 1. Factorial using Recursion
# ------------------------------------------
# Example: 5! = 5 * 4 * 3 * 2 * 1 = 120
# Base case: 0! = 1 and 1! = 1
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("factorial(5) =", factorial(5))   # Output: 120


# ------------------------------------------
# 2. Normal Fibonacci (Slow for big n)
# ------------------------------------------
# Series: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55 ...
# Rule: fib(n) = fib(n-1) + fib(n-2)
# Problem: repeats the same calls many times -> O(2^n)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

print("fibonacci(10) =", fibonacci(10))   # Output: 55


# ------------------------------------------
# 3. Memoized Fibonacci (Fast!)
# ------------------------------------------
# Store known answers in a dictionary -> each value calculated only once -> O(n)
known = {0: 0, 1: 1}

def fib_memo(n):
    if n in known:              # already calculated? return it!
        return known[n]

    result = fib_memo(n - 1) + fib_memo(n - 2)
    known[n] = result           # save result for next time
    return result

print("fib_memo(10) =", fib_memo(10))     # Output: 55
print("fib_memo(30) =", fib_memo(30))     # Output: 832040 (instant!)
print("Saved values in dict:", len(known))
