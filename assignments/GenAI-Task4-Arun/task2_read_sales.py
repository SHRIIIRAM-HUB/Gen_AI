# 1. Read entire file using .read()
with open("sales_data.txt", "r") as file:
    full_content = file.read()
    print("--- 1. Entire file (.read()) ---")
    print(full_content)

# 2. Read first line using .readline()
with open("sales_data.txt", "r") as file:
    first_line = file.readline().strip()
    print("--- 2. First line (.readline()) ---")
    print(first_line)

# 3. Read all lines using .readlines() and convert to list of integers
with open("sales_data.txt", "r") as file:
    raw_lines = file.readlines()
    sales_integers = [int(line.strip()) for line in raw_lines if line.strip()]
    print("--- 3. Sales as list of integers (.readlines()) ---")
    print(sales_integers)