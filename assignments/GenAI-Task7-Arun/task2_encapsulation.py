class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.__price = 0
        self.category = category
        self.set_price(price)

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Invalid price! Price must be greater than 0.")

    def get_info(self):
        print(f"Product: {self.name} | Category: {self.category} | Price: {self.__price}")

    def apply_discount(self, percent):
        discount_amount = (self.__price * percent) / 100
        return self.__price - discount_amount


item = Product("Gaming Headset", 1999, "Audio")
item.get_info()

item.set_price(2499)
print("Updated price:", item.get_price())

item.set_price(-500)
print("Price after invalid update:", item.get_price())