# ==========================================
# CHAPTER 05 - 01: CLASSES & CONSTRUCTORS
# ==========================================
# Quick Revision:
# - class  = blueprint (template)
# - object = actual item created from a class: s1 = Student("Piyush", 21)
# - __init__(self, ...) = constructor, runs AUTOMATICALLY when creating an object.
# - self   = refers to the current object being created or used.
# - Tip: Don't name a method `print`; use names like `display()`.


class Student:
    def __init__(self, name, age):
        print("Initialized:", name)
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name, "| Age:", self.age)


# Creating objects (must pass both name and age!)
s1 = Student("Piyush", 21)
s2 = Student("Surbhi", 20)

print("\n--- Display Students ---")
s1.display()    # Output: Name: Piyush | Age: 21
s2.display()    # Output: Name: Surbhi | Age: 20

# Direct attribute access
print("s1's name:", s1.name)
