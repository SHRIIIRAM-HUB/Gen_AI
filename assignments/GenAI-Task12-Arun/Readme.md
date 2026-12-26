# Assignment 12: Seaborn (Relational, Distribution, Categorical & Multi-Plots)

## Overview

This assignment performs Exploratory Data Analysis (EDA) using **Seaborn** (along with Pandas and Matplotlib) on a single real-world dataset to demonstrate relational, distribution, bivariate, matrix, categorical, regression, and multi-plot visualizations.

## Dataset

- **Dataset:** Student Depression Dataset (`student_depression_dataset.csv`)
- **Expected local path:** `pandas/datasets/student_depression_dataset.csv` (ignored via `.gitignore` using `*.csv`)
- **Helper / derived fields used in the notebook:**
  - `Depression_Label`: Mapped readable labels (`No` / `Yes`) from `Depression`
  - `Sleep_Clean`: Trimmed and quote-cleaned values from `Sleep Duration`
  - `df_sample`: Reproducible sample (`random_state=42`) used for faster, more readable scatter, pair, and regression plots while keeping full data for aggregations

## Project Structure

```text
assignments/GenAI-Task12-Arun/
├── seaborn.ipynb
└── Readme.md
