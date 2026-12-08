new_sales = [5000, 2500, 1700]

# 1. Append new sales to sales_data.txt
with open("sales_data.txt", "a") as file:
    for amount in new_sales:
        file.write(f"{amount}\n")

# 2. Reopen and print entire updated file, plus total lines (optional extra)
with open("sales_data.txt", "r") as file:
    updated_content = file.read()
    print("--- Updated sales_data.txt ---")
    print(updated_content)

with open("sales_data.txt", "r") as file:
    lines = file.readlines()
    print("Total lines after appending:", len(lines))