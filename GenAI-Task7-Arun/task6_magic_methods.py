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


product1 = Product("USB Hub", 1299, "Accessories")
product2 = Product("Webcam", 2499, "Peripherals")

print(product1)
print(product2)

combined_price = product1 + product2
print("Combined price:", combined_price)