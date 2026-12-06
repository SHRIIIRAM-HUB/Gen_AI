def factorial(n):
    if n < 0:
        print("Error: Factorial is not defined for negative numbers.")
        return None

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Test cases
print("factorial(5):", factorial(5))
print("factorial(0):", factorial(0))
print("factorial(-3):", factorial(-3))