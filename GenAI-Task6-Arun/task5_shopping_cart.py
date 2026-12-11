cart = []

while True:
    user_input = input("Enter item price (or 'q' to finish): ").strip()

    if user_input.lower() == "q":
        break

    try:
        price = float(user_input)
        if price < 0:
            raise ValueError("Price cannot be negative.")
        cart.append(price)
        print(f"Added {price:.2f} to cart.")
    except ValueError as err:
        print(f"Invalid entry ({err}). Please enter a valid non-negative number or 'q'.")

total_items = len(cart)
total_bill = sum(cart)

print("\n--- Shopping Cart Summary ---")
print(f"Total items: {total_items}")
print(f"Total bill: {total_bill:.2f}")