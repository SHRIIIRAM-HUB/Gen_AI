raw_input = input("Enter order amount: ")

# Convert input to number and handle non-numeric input
try:
    order_amount = float(raw_input)
except ValueError:
    print("Invalid input! Please enter a valid numeric order amount.")
    raise SystemExit

# Determine discount percentage using if / elif / else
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

print("Order Amount:", order_amount)
print("Discount:", str(discount_percent) + "%")
print("Final Amount:", final_amount)