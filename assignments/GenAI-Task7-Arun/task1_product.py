class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(f"Product: {self.name} | Category: {self.category} | Price: {self.price}")

    def apply_discount(self, percent):
        discount_amount = (self.price * percent) / 100
        return self.price - discount_amount


product1 = Product("Wireless Mouse", 799, "Accessories")
product2 = Product("Mechanical Keyboard", 2999, "Peripherals")

product1.get_info()
product2.get_info()

print("Discounted price (10% off mouse):", product1.apply_discount(10))