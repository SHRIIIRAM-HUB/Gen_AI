class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(f"Product: {self.name} | Category: {self.category} | Price: {self.price}")


class ElectronicProduct(Product):
    def __init__(self, name, price, category, warranty_years):
        super().__init__(name, price, category)
        self.warranty_years = warranty_years

    def get_info(self):
        print(
            f"Product: {self.name} | Category: {self.category} | "
            f"Price: {self.price} | Warranty: {self.warranty_years} years"
        )


gadget = ElectronicProduct("Smart TV", 34999, "Electronics", 2)
gadget.get_info()