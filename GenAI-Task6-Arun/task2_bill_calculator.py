prices = [120, 350, "abc", 500, -200, 800]
total = 0

for item in prices:
    try:
        if not isinstance(item, (int, float)) or isinstance(item, bool):
            raise TypeError(f"Invalid type for price: {item!r}")
        if item < 0:
            raise ValueError("Negative price not allowed")
        total += item
        print(f"Added {item}. Running total: {total}")
    except TypeError as err:
        print(f"TypeError skipped ({item!r}): {err}. Running total: {total}")
    except ValueError as err:
        print(f"ValueError skipped ({item!r}): {err}. Running total: {total}")

print(f"\nFinal Total Bill: {total}")