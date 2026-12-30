# ==========================================
# CHAPTER 06 - 01: LOGGING BASICS
# ==========================================
# Run from main project folder: Cloud_Data_Engineering
#
# Quick Revision:
# - Use `logging` instead of `print()` in real pipelines (adds timestamps & levels).
# - Levels from LOWEST to HIGHEST:
#     DEBUG < INFO < WARNING < ERROR < CRITICAL
# - If level=logging.INFO, DEBUG messages are IGNORED; INFO and above are saved.
# - Format meaning:
#     %(asctime)s   -> date and time
#     %(levelname)s -> INFO / WARNING / ERROR ...
#     %(message)s   -> your message

import logging

logging.basicConfig(
    filename="data/logs.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# Write log messages
logging.debug("This is a debug message (ignored because level=INFO)")
logging.info("Data extraction started")
logging.warning("Some records have missing values")
logging.error("Database connection failed")
logging.critical("Pipeline execution failed")

print("Log messages saved to data/logs.log")

# Show last 4 lines of the log file so you can see the output right away
print("\n--- Last 4 lines of data/logs.log ---")
with open("data/logs.log", "r", encoding="utf-8") as file:
    lines = file.readlines()
    for line in lines[-4:]:
        print(line.strip())
