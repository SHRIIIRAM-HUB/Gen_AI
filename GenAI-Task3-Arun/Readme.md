# GenAI - Assignment 3 (Functions: User-Defined, Recursive, Lambda, map(), filter())

## Overview

This folder contains solutions for Assignment 3 focused on reusable Python functions, default arguments, recursion, `lambda` expressions, `map()`, `filter()`, and a function-driven menu loop without using classes, packages, exceptions, or file handling.

## Files Included

- `task1_discount.py` — Defines `apply_discount(price, discount_percent=5)` with a 60% discount cap and tests it on sample inputs.
- `task2_factorial.py` — Implements recursive `factorial(n)` handling `0` and `1` base cases and printing an error for negative numbers.
- `task3_gst.py` — Creates a `lambda` function `gst` for 18% GST along with an extra combined GST + discount `lambda`.
- `task4_map_gst.py` — Applies the `gst` `lambda` to a list of prices using `map()` and prints original and updated lists.
- `task5_filter_prices.py` — Uses `filter()` to separate prices greater than 500 from prices less than or equal to 500.
- `task6_process_prices.py` — Defines `process_prices(prices)` using `map()` + `lambda` for a 10% discount and `filter()` for prices above 300.
- `task7_menu.py` — Builds `add_price`, `get_average_price`, and `get_max_price` functions inside a `while`-loop menu (`1`, `2`, `3`, `q`).

## How to Run

Run each script from inside the `GenAI-Task3-Arun` folder:

python task1_discount.py
python task2_factorial.py
python task3_gst.py
python task4_map_gst.py
python task5_filter_prices.py
python task6_process_prices.py
python task7_menu.py
