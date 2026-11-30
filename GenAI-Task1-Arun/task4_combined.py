# Sample data consistent with previous tasks (excluding removed 'Webcam')
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Smartwatch"]
categories = ["Electronics", "Accessories", "Accessories", "Electronics", "Audio", "Accessories"]
price_dict = {
    "Laptop": 55000,
    "Mouse": 850,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Headphones": 2500,
    "Smartwatch": 4500
}

# 1. Create list of tuples: (product_name, price, category)
catalog = []
for i in range(len(products)):
    name = products[i]
    price = price_dict[name]
    category = categories[i]
    catalog.append((name, price, category))

print("Catalog:", catalog)

# 2. Map each category to a list of product names
category_to_products = {}
for name, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(name)

print("Category to products:", category_to_products)

# 3. Print all products belonging to the category with maximum products
max_category = max(category_to_products, key=lambda cat: len(category_to_products[cat]))
print("Category with maximum products:", max_category)
print("Products in that category:", category_to_products[max_category])