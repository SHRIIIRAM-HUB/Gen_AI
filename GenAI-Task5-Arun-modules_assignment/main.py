import math_utils
from math_utils import square
import string_utils
import shop_package.discount as disc
from shop_package.billing import calculate_total
from shop_package.discount import flat_discount
from shop_package.billing import apply_tax

print("--- Task 1: math_utils ---")
print("Add (10 + 5):", math_utils.add(10, 5))
print("Subtract (10 - 5):", math_utils.subtract(10, 5))
print("Square of 6:", square(6))

print("\n--- Task 2: string_utils ---")
sample_text = "hello python modules and packages"
print("Capitalized:", string_utils.capitalize_words(sample_text))
print("Reversed:", string_utils.reverse_string(sample_text))
print("Word Count:", string_utils.word_count(sample_text))

print("\n--- Task 3 & 4: shop_package ---")
discounted = disc.apply_discount(1000, 10)
flat_discounted = flat_discount(1000)
total_bill = calculate_total([100, 200, 300])
final_with_tax = apply_tax(total_bill)

print("10% Discount on 1000:", discounted)
print("Flat 50 Discount on 1000:", flat_discounted)
print("Total Bill ([100, 200, 300]):", total_bill)
print("Total Bill with 5% Tax:", final_with_tax)