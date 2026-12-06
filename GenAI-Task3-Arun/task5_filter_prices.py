prices = [100, 250, 400, 1200, 50, 2000, 850]

above_500 = list(filter(lambda price: price > 500, prices))
up_to_500 = list(filter(lambda price: price <= 500, prices))

print("Prices greater than 500:", above_500)
print("Prices less than or equal to 500:", up_to_500)