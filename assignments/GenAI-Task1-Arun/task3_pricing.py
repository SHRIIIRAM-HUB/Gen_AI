# 1. Create price_dict with at least 6 product-price entries
price_dict = {
    "Laptop": 55000,
    "Mouse": 700,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Headphones": 2500,
    "Webcam": 3000
}
print("Initial price_dict:", price_dict)

# 2a. Add a new product with price
price_dict["Smartwatch"] = 4500
print("After adding Smartwatch:", price_dict)

# 2b. Update price of an existing product
price_dict["Mouse"] = 850
print("After updating Mouse price:", price_dict)

# 2c. Remove a product safely (handle missing product without error)
removed_price = price_dict.pop("Tablet", None)
if removed_price is None:
    print("'Tablet' not found in price_dict, nothing removed.")

price_dict.pop("Webcam", None)
print("After removing Webcam:", price_dict)

# 3. Print average price using dictionary values and basic arithmetic
total_price = sum(price_dict.values())
average_price = total_price / len(price_dict)
print("Average price:", average_price)

# Extra: Print product with maximum and minimum price
max_product = max(price_dict, key=price_dict.get)
min_product = min(price_dict, key=price_dict.get)
print("Highest priced product:", max_product, "-", price_dict[max_product])
print("Lowest priced product:", min_product, "-", price_dict[min_product])