sales = [1200, 450, 980, 1500, 3000]

# 1. Write each sale on a new line
with open("sales_data.txt", "w") as file:
    for amount in sales:
        file.write(f"{amount}\n")

# 2. Reopen and print contents
with open("sales_data.txt", "r") as file:
    print("Contents of sales_data.txt (line by line):")
    print(file.read())

# Optional extra: comma-separated format in a separate file
with open("sales_comma.txt", "w") as comma_file:
    comma_file.write(",".join(str(amount) for amount in sales))

with open("sales_comma.txt", "r") as comma_file:
    print("Contents of sales_comma.txt (comma-separated):")
    print(comma_file.read())