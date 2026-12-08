products = []

for i in range(1, 4):
    name = input(f"Enter product {i} name: ").strip()
    price = input(f"Enter price for {name}: ").strip()
    products.append((name, price))

# Write products in "ProductName | Price" format
with open("products.txt", "w") as file:
    for name, price in products:
        file.write(f"{name} | {price}\n")

# Read and print each line with proper formatting
print("\n--- Saved Products (products.txt) ---")
with open("products.txt", "r") as file:
    for index, line in enumerate(file, start=1):
        clean_line = line.strip()
        if clean_line:
            print(f"{index}. {clean_line}")