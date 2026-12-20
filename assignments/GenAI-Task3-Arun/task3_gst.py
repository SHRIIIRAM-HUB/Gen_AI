gst = lambda price: price + (0.18 * price)

# Test case
print("Price 100 after 18% GST:", gst(100))

# Optional extra: final price after GST and discount
final_price_with_gst_and_discount = lambda price, discount_percent: (price + (0.18 * price)) * (1 - discount_percent / 100)
print("Price 100 with 18% GST and 10% discount:", final_price_with_gst_and_discount(100, 10))