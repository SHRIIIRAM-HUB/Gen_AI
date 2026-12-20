# Assignment 6: Exception Handling

## Overview

Python exception handling utilities covering `try`, `except`, multiple `except` blocks, `else`, `finally`, and raising custom exceptions (`raise`) for safe input validation, billing, file reading, and a shopping cart loop.

## Tasks Included

- **Task 1 (`task1_safe_division.py`):** Safe division handling `ValueError` and `ZeroDivisionError`, printing the result in `else` and `"Operation Complete"` in `finally`.

- **Task 2 (`task2_bill_calculator.py`):** Iterates through product prices, handles `TypeError` and raises `ValueError("Negative price not allowed")`, skipping invalid items while tracking the running total.

- **Task 3 (`task3_age_validator.py`):** Implements `check_age(age)` raising `ValueError("Age must be between 1 and 120")` for out-of-range ages and catches errors from user input.

- **Task 4 (`task4_file_reader.py`):** Safely reads the first 3 lines of a file while handling `FileNotFoundError` and `PermissionError`, with `"File operation attempted."` in `finally`.

- **Task 5 (`task5_shopping_cart.py`):** Interactive shopping cart loop accepting item prices until `'q'`, handling `ValueError` and negative prices, and printing total items and total bill.

## How to Run

1. Open a terminal in the `GenAI-Task6-Arun` directory.
2. Activate your Python environment (if applicable).
3. Run any task script individually, for example:

   ```bash
   python task1_safe_division.py
   python task2_bill_calculator.py
   python task3_age_validator.py
   python task4_file_reader.py
   python task5_shopping_cart.py
