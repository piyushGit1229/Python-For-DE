# ==========================================
# CHAPTER 05 - 02: CLASS VS INSTANCE VARIABLES
# ==========================================
# Quick Revision:
# - Class variable    -> defined directly inside class, SHARED by all objects.
# - Instance variable -> defined with `self.x` inside __init__, UNIQUE per object.
# - If you do `e1.company = "Google"`, it creates a personal copy on e1 only.
#   (e2 and Employee.company stay "HCL TECH".)
# - IMPORTANT: Never put a mutable list like `logs = []` as a class variable
#   if each object needs its own list! Always put `self.logs = []` in __init__.


# ------------------------------------------
# 1. Class Variable vs Instance Variable
# ------------------------------------------
class Employee:
    company = "HCL TECH"   # class variable (shared)

    def __init__(self, name, salary):
        self.name = name        # instance variable (unique)
        self.salary = salary    # instance variable (unique)

    def display_details(self):
        print(f"Name: {self.name} | Salary: {self.salary} | Company: {self.company}")

    def calculate_bonus(self):
        bonus = self.salary * 0.10
        print(f"Bonus for {self.name}: {bonus}")


e1 = Employee("Piyush", 50000)
e2 = Employee("Subham", 60000)

e1.display_details()
e1.calculate_bonus()        # MUST use () to call the method!

print("\n--- Changing class variable on e1 only ---")
print("Employee.company:", Employee.company)   # HCL TECH
e1.company = "Google"                          # changes ONLY e1
print("e1.company      :", e1.company)         # Google
print("e2.company      :", e2.company)         # HCL TECH (unchanged)
print("Employee.company:", Employee.company)   # HCL TECH (unchanged)


# ------------------------------------------
# 2. Separate List per Object (self.logs = [])
# ------------------------------------------
print("\n--- Separate logs per pipeline ---")

class DataPipeline:
    def __init__(self, name):
        self.name = name
        self.logs = []      # instance variable -> separate list for each object!

    def add_log(self, message):
        self.logs.append(message)


p1 = DataPipeline("Customer")
p2 = DataPipeline("Sales")

p1.add_log("Customer Data Extracted")
p1.add_log("Customer Data Transformed")
p2.add_log("Sales Data Extracted")

print("Customer logs:", p1.logs)
print("Sales logs   :", p2.logs)
