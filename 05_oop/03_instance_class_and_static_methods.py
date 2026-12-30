# ==========================================
# CHAPTER 05 - 03: INSTANCE, CLASS & STATIC METHODS
# ==========================================
# Quick Revision (3 Method Types):
# 1. Instance method -> takes `self`  | works on ONE object's data
# 2. Class method    -> @classmethod, takes `cls` | works on CLASS variables
# 3. Static method   -> @staticmethod, no self/cls | helper function inside class


class Pipeline:
    platform = "Azure"
    total_pipelines = 0

    def __init__(self, name, records):
        # Fixed from old notes: `def __init__` (space!) and `total_pipelines`
        self.name = name
        self.records = records
        Pipeline.total_pipelines += 1

    # 1. Instance Method (uses self)
    def display_info(self):
        print(f"Pipeline: {self.name} | Records: {self.records}")

    # 2. Class Method (uses cls)
    @classmethod
    def display_platform(cls):
        print("Platform:", cls.platform)

    @classmethod
    def display_total_pipelines(cls):
        print("Total Pipelines Created:", cls.total_pipelines)

    # 3. Static Method (uses neither self nor cls)
    @staticmethod
    def is_valid_record_count(records):
        return records >= 0


p1 = Pipeline("Customer Pipeline", 5000)
p2 = Pipeline("Sales Pipeline", 10000)

print("--- 1. Instance Methods ---")
p1.display_info()
p2.display_info()

print("\n--- 2. Class Methods ---")
Pipeline.display_platform()
Pipeline.display_total_pipelines()

print("\n--- 3. Static Method ---")
print("5000 valid?:", Pipeline.is_valid_record_count(5000))   # True
print("-10 valid? :", Pipeline.is_valid_record_count(-10))    # False
