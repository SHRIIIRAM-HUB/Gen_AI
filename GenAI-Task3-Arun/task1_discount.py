def apply_discount(price, discount_percent=5):
    if discount_percent > 60:
        discount_percent = 60

    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price


# Test cases
print("1000 with 10% discount:", apply_discount(1000, 10))
print("500 with default 5% discount:", apply_discount(500))