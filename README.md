# Python & Cloud Data Engineering — Simple Revision Notes

Simple, top-to-bottom Python revision files. No unnecessary wrapper functions or type-hint clutter — just clean basic code with comments and expected outputs so you can revise every topic fast.

## Chapter Map

| Chapter | File | What You Revise |
| --- | --- | --- |
| **01. Python Fundamentals** | [`01_python_fundamentals/01_functions_and_control_flow.py`](01_python_fundamentals/01_functions_and_control_flow.py) | Print, variables, data types, operators, `if/elif/else`, `for`, `while`, `break`, `continue`, basic functions |
| | [`01_python_fundamentals/02_recursion_and_memoization.py`](01_python_fundamentals/02_recursion_and_memoization.py) | Recursion (`factorial`), normal Fibonacci, memoized Fibonacci |
| **02. Data Structures** | [`02_data_structures/01_strings.py`](02_data_structures/01_strings.py) | Indexing, slicing, immutability, string methods, find index, common letters, reverse/palindrome |
| | [`02_data_structures/02_lists_aliasing_and_copying.py`](02_data_structures/02_lists_aliasing_and_copying.py) | List methods, `sort()` vs `sorted()`, string ↔ list, `==` vs `is`, aliasing, shallow vs deep copy |
| | [`02_data_structures/03_dictionaries.py`](02_data_structures/03_dictionaries.py) | Create, `.get()`, add/update/pop, looping, histogram (frequency counter) |
| | [`02_data_structures/04_tuples.py`](02_data_structures/04_tuples.py) | Tuples, unpacking, tuple → list → tuple, basic sets |
| **03. File Handling & Exceptions** | [`03_file_handling_and_exceptions/01_text_file_handling.py`](03_file_handling_and_exceptions/01_text_file_handling.py) | Modes (`r`, `w`, `a`), `with open()`, reading 3 ways, `os` basics |
| | [`03_file_handling_and_exceptions/02_exception_handling.py`](03_file_handling_and_exceptions/02_exception_handling.py) | `try/except/else/finally`, `FileNotFoundError`, `ValueError`, `ZeroDivisionError`, custom exceptions |
| **04. Structured Data & Dates** | [`04_structured_data_and_dates/01_csv_handling.py`](04_structured_data_and_dates/01_csv_handling.py) | `csv.reader`, `csv.DictReader`, `csv.writer` |
| | [`04_structured_data_and_dates/02_json_handling.py`](04_structured_data_and_dates/02_json_handling.py) | `json.load`, `json.dump`, safe load → add → write, `loads`/`dumps` |
| | [`04_structured_data_and_dates/03_pandas_chunks_and_datetime.py`](04_structured_data_and_dates/03_pandas_chunks_and_datetime.py) | `pd.read_csv(..., chunksize=...)`, `date.today()`, `datetime.now()`, `strftime()` |
| **05. OOP** | [`05_oop/01_classes_and_constructors.py`](05_oop/01_classes_and_constructors.py) | Class, object, `__init__`, `self` |
| | [`05_oop/02_class_vs_instance_variables.py`](05_oop/02_class_vs_instance_variables.py) | Class vs instance variables, shadowing, `self.logs = []` in `__init__` |
| | [`05_oop/03_instance_class_and_static_methods.py`](05_oop/03_instance_class_and_static_methods.py) | Instance method, `@classmethod`, `@staticmethod` |
| **06. Logging** | [`06_logging/01_logging_basics.py`](06_logging/01_logging_basics.py) | Levels (`DEBUG` → `CRITICAL`), format string, saving to `data/logs.log` |
| **07. Mini ETL Project** | [`07_mini_etl_project/etl_pipeline.py`](07_mini_etl_project/etl_pipeline.py) | Simple step-by-step Extract → Transform → Load with logging |

## How to Run

Run from the main folder (`Cloud_Data_Engineering`):

```powershell
.\.venv\Scripts\python.exe 01_python_fundamentals\01_functions_and_control_flow.py
.\.venv\Scripts\python.exe 07_mini_etl_project\etl_pipeline.py
```

## Notes

- `data/` holds sample files (`employee.csv`, `employees.json`, `file_handling.txt`) and outputs.
- `_archive/` holds your original old files for backup.
- `01_python_fundamentals/Practice.py` was left untouched.
