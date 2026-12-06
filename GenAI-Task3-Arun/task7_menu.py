def add_price(prices_list, price):
    prices_list.append(price)


def get_average_price(prices_list):
    return sum(prices_list) / len(prices_list)


def get_max_price(prices_list):
    return max(prices_list)


prices = []

while True:
    print("\n--- Price Menu ---")
    print("1 -> Add price")
    print("2 -> Show average price")
    print("3 -> Show highest price")
    print("q -> Quit")

    choice = input("Enter choice: ").strip().lower()

    if choice == "q":
        print("Exiting menu. Goodbye!")
        break

    elif choice == "1":
        raw_val = input("Enter price: ").strip()
        if raw_val.replace(".", "", 1).isdigit():
            value = float(raw_val)
            add_price(prices, value)
            print("Added price:", value)
        else:
            print("Invalid input! Please enter a valid positive number.")

    elif choice == "2":
        if len(prices) == 0:
            print("No prices added yet.")
        else:
            print("Average price:", get_average_price(prices))

    elif choice == "3":
        if len(prices) == 0:
            print("No prices added yet.")
        else:
            print("Highest price:", get_max_price(prices))

    else:
        print("Invalid choice! Please select 1, 2, 3, or q.")