import numpy as np

sales = np.array([1200, 1500, 900, 2000, 1800, 1700, 1600])

total_sales = np.sum(sales)
avg_sales = np.mean(sales)
highest_day = int(np.argmax(sales)) + 1
lowest_day = int(np.argmin(sales)) + 1
std_sales = np.std(sales)
above_avg_sales = sales[sales > avg_sales]

print("Total weekly sales:", total_sales)
print("Average daily sales:", avg_sales)
print(f"Highest sales day: Day {highest_day} ({np.max(sales)})")
print(f"Lowest sales day: Day {lowest_day} ({np.min(sales)})")
print("Standard deviation of sales:", std_sales)
print("Above average sales values:", above_avg_sales)