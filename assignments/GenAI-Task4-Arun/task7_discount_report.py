prices = {
    "Mouse": 500,
    "Keyboard": 800,
    "Monitor": 7000,
    "Pendrive": 400,
    "Camera": 5000
}

discount_percent = float(input("Enter discount percentage: "))

discounted_prices = []

with open("discount_report.txt", "w") as file:
    file.write("Product | Original Price | Discounted Price\n")
    for product, original_price in prices.items():
        discounted_price = original_price - (original_price * discount_percent / 100)
        discounted_prices.append(discounted_price)
        file.write(f"{product} | {original_price} | {discounted_price:.2f}\n")

    # Optional extra summary at the bottom of the file
    total_items = len(prices)
    avg_discounted_price = sum(discounted_prices) / total_items if total_items > 0 else 0
    file.write("\nSummary\n")
    file.write(f"Total Items: {total_items}\n")
    file.write(f"Average Discounted Price: {avg_discounted_price:.2f}\n")

# Read and print the report to the terminal
with open("discount_report.txt", "r") as file:
    print("\n--- discount_report.txt ---")
    print(file.read())