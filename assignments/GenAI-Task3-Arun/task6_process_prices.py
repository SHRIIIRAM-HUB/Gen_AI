def process_prices(prices):
    discounted_prices = list(map(lambda p: p * 0.9, prices))
    filtered_prices = list(filter(lambda p: p > 300, discounted_prices))
    return discounted_prices, filtered_prices


# Test case
discounted, filtered = process_prices([100, 500, 900, 50, 750])
print("Discounted prices (10% off):", discounted)
print("Filtered prices (> 300):", filtered)