# Assignment 5: Importing, Creating Modules & Packages

## Overview

Created reusable Python modules (`math_utils.py`, `string_utils.py`) and a package (`shop_package` with `discount.py`, `billing.py`, and `__init__.py`), then tested them in `main.py`.

## Structure & Tasks

- **Task 1 (`math_utils.py`):** Implemented `add(a, b)`, `subtract(a, b)`, and `square(n)`, imported via both `import math_utils` and `from math_utils import square`.

- **Task 2 (`string_utils.py`):** Implemented `capitalize_words(text)`, `reverse_string(text)`, and `word_count(text)` and tested in `main.py`.

- **Task 3 (`shop_package/`):** Created `discount.py` (`apply_discount`, `flat_discount`), `billing.py` (`calculate_total`, `apply_tax`), and `__init__.py`.

- **Task 4 (`main.py`):** Imported package modules/functions (including alias `import shop_package.discount as disc` and `from shop_package.billing import calculate_total`) and verified all outputs.

## How to Run

1. Open a terminal in the `GenAI-Task5-Arun-modules_assignment` directory.
2. Activate your Python environment (if applicable).
3. Run the entry script:

   ```bash

  python main.py
  