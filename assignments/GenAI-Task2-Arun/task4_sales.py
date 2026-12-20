daily = [200, 150, 0, 400, 50, -1, 300]

total_sales = 0

for sale in daily:
    if sale == -1:
        print("Corrupted data (-1) found! Stopping processing.")
        break

    if sale == 0:
        print("No sales today (0). Skipping...")
        continue

    total_sales += sale
    print(f"Added {sale} | Running total: {total_sales}")

print("Final total sales:", total_sales)