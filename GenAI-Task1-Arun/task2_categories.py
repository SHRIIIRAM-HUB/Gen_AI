# 1. Parallel list for categories (matching length with products) and convert to set
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Webcam"]
categories = ["Electronics", "Accessories", "Accessories", "Electronics", "Audio", "Accessories"]

categories_set = set(categories)
print("Initial categories set:", categories_set)

# 2. Add a new category and show duplicates are ignored
categories_set.add("Storage")
categories_set.add("Electronics")  # Duplicate - will be ignored
print("After adding new & duplicate category:", categories_set)

# 3. Check if a category exists (prints boolean True/False)
print("Is 'Audio' in categories_set?", "Audio" in categories_set)
print("Is 'Furniture' in categories_set?", "Furniture" in categories_set)

# Extra: Total number of unique categories
print("Total unique categories:", len(categories_set))