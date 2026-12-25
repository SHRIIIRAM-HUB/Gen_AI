# Assignment 11: Matplotlib (Core Plot Types & Visualization)

## Dataset

- Source: Kaggle — Retail Sales (`adsamardeep/retail-sales`)
- Files used locally (ignored via `.gitignore`): `data/Retail 2009-10.csv` and `data/Retail 2010-11.csv`
- Derived fields: `Sales = Quantity * Price`, `YearMonth`, `Year`

## Constraints Followed

- Used only `matplotlib.pyplot as plt` (no Seaborn, no Pandas `.plot()` shortcuts).
- All 7 tasks separated clearly inside `matplotlib.ipynb`.

## Tasks Completed

1. **Line Plot:** Monthly sales trend (`2009-2011`).
2. **Scatter Plot:** Relationship between `Quantity` and `Price` (filtered for readability).
3. **Bar Plots:** Vertical and horizontal bar charts for top 8 countries by total sales.
4. **Multiple Bar Plot:** Yearly sales comparison across top 5 countries using offset bars and legend.
5. **Stacked Bar Chart:** Stacked yearly sales per country for top 5 countries.
6. **Histogram:** Unit price distribution (`0` to `50`) with binned frequencies.
7. **Pie Chart:** Market share of top 5 countries vs `Other` with percentages.
