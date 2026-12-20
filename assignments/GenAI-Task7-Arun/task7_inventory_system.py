class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def __str__(self):
        return f"Product({self.name}, {self.price}, {self.category})"

    def __add__(self, other):
        if isinstance(other, Product):
            return self.price + other.price
        return self.price + other


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"Added to inventory: {product}")

    def remove_product(self, name):
        for i, item in enumerate(self.products):
            if item.name.lower() == name.lower():
                removed = self.products.pop(i)
                print(f"Removed from inventory: {removed.name}")
                return
        print(f"Product '{name}' not found in inventory.")

    def get_total_value(self):
        return sum(item.price for item in self.products)

    def show_all_products(self):
        if not self.products:
            print("Inventory is empty.")
            return
        print("Products in inventory:")
        for item in self.products:
            print(f" - {item}")


class Store:
    def __init__(self, store_name):
        self.store_name = store_name
        self.inventory = Inventory()

    def add_new_product(self):
        name = input("Enter product name: ").strip()
        price = float(input("Enter product price: ").strip())
        category = input("Enter product category: ").strip()
        product = Product(name, price, category)
        self.inventory.add_product(product)
        return product

    def show_summary(self):
        total_items = len(self.inventory.products)
        total_value = self.inventory.get_total_value()
        print(f"\n--- {self.store_name} Summary ---")
        print(f"Total items: {total_items}")
        print(f"Total inventory value: {total_value}")


# 1. Create a Store object
store = Store("TechMart Online")

# 2. Add 3 products (using add_new_product for interactive input)
p1 = store.add_new_product()
p2 = store.add_new_product()
p3 = store.add_new_product()

# 3. Show summary & inventory list
store.inventory.show_all_products()
store.show_summary()

# 4. Use __add__ to combine prices of two products
print(f"\nCombined price of {p1.name} and {p2.name}: {p1 + p2}")