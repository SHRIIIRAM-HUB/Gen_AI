class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(f"Product: {self.name} | Category: {self.category} | Price: {self.price}")


class Laptop(Product):
    def __init__(self, name, price, category, ram_gb):
        super().__init__(name, price, category)
        self.ram_gb = ram_gb

    def get_info(self):
        print(f"[Laptop] {self.name} ({self.ram_gb}GB RAM) - Rs.{self.price} [{self.category}]")


class Mobile(Product):
    def __init__(self, name, price, category, network_gen):
        super().__init__(name, price, category)
        self.network_gen = network_gen

    def get_info(self):
        print(f"[Mobile] {self.name} | {self.network_gen} | Price: Rs.{self.price} | {self.category}")


devices = [
    Laptop("ThinkPad E14", 62999, "Computers", 16),
    Mobile("Galaxy S24", 69999, "Smartphones", "5G"),
]

for device in devices:
    device.get_info()