# 1. Create products list with at least 6 items
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Webcam"]

# 2. Create sample_product tuple: (product_name, price, category)
sample_product = ("Laptop", 55000, "Electronics")

# 3. Print 2nd (index 1) and last (index -1) product
print("2nd product:", products[1])
print("Last product:", products[-1])

# 4. Append two new products and print updated list
products.append("Smartwatch")
products.append("USB Hub")
print("Updated products:", products)

# Extra: Convert tuple to list, update price, convert back to tuple
temp_product = list(sample_product)
temp_product[1] = 52000
sample_product = tuple(temp_product)
print("Updated sample_product:", sample_product)