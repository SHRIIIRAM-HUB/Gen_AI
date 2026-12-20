# Assignment 4: File Handling (Read, Write, Append, Modes)

## Overview

Python file handling utilities built using `with open()` and standard Python features (without external libraries like `pandas` or `csv`).

## Tasks Included

- **Task 1 (`task1_write_sales.py`):** Writes sales records to `sales_data.txt` (one per line) and reads them back, plus an optional comma-separated output (`sales_comma.txt`).

- **Task 2 (`task2_read_sales.py`):** Reads `sales_data.txt` using `.read()`, `.readline()`, and `.readlines()` (cleaned and converted into a list of integers).

- **Task 3 (`task3_append_sales.py`):** Appends new sales (`5000`, `2500`, `1700`) to `sales_data.txt`, prints the updated file, and counts total lines.

- **Task 4 (`task4_summary_report.py`):** Calculates and prints Total Sales, Highest Sale, Lowest Sale, and Average Sale from `sales_data.txt`.

- **Task 5 (`task5_products.py`):** Takes 3 product names and prices from user input, saves them in `ProductName | Price` format in `products.txt`, and prints formatted lines.

- **Task 6 (`task6_safe_read.py`):** Checks file existence using `os.path.exists()` before reading, printing `"File not found. Please check the filename."` if missing.

- **Task 7 (`task7_discount_report.py`):** Applies a user-provided discount percentage to product prices and exports `Product | Original Price | Discounted Price` along with a summary to `discount_report.txt`.
