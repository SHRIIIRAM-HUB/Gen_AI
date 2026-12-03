orders = []

while True:
    print("\n--- Order Menu ---")
    print("1 - Add order amount")
    print("2 - Show all orders and totals after discounts")
    print("q - Quit")

    choice = input("Enter your choice: ").strip().lower()

    if choice == "q":
        print("Exiting menu. Goodbye!")
        break

    elif choice == "1":
        raw_amount = input("Enter order amount: ")
        try:
            amount = float(raw_amount)
            if amount < 0:
                print("Order amount cannot be negative.")
                continue
            orders.append(amount)
            print("Added order:", amount)
        except ValueError:
            print("Invalid order amount! Please enter a number.")
            continue

    elif choice == "2":
        if len(orders) == 0:
            print("No orders added yet.")
            continue

        total_after_discount = 0
        print("\nOrder Amount -> Discount% -> Final Amount")
        print("-" * 42)

        for order_amount in orders:
            if order_amount >= 2000:
                discount_percent = 15
            elif order_amount >= 1500:
                discount_percent = 10
            elif order_amount >= 1000:
                discount_percent = 7
            else:
                discount_percent = 0

            final_amount = order_amount - (order_amount * (discount_percent / 100))
            total_after_discount += final_amount
            print(f"{order_amount} -> {discount_percent}% -> {final_amount}")

        print("-" * 42)
        print("Total after discounts:", total_after_discount)

    else:
        print("Invalid menu choice! Please select 1, 2, or q.")
        continue