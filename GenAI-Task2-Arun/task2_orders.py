orders = [1200, 2500, 800, 1750, 3000]

total_revenue = 0
discounted_orders_count = 0

print("Order Amount -> Discount% -> Final Amount")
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

    discount_amount = order_amount * (discount_percent / 100)
    final_amount = order_amount - discount_amount

    total_revenue += final_amount
    if discount_percent > 0:
        discounted_orders_count += 1

    print(f"{order_amount} -> {discount_percent}% -> {final_amount}")

print("-" * 42)
print("Total Revenue after discounts:", total_revenue)
print("Orders that received a discount:", discounted_orders_count)