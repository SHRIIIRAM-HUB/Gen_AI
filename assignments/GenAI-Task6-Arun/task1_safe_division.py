try:
    numerator = float(input("Enter numerator: "))
    denominator = float(input("Enter denominator: "))
    result = numerator / denominator
except ValueError:
    print("Invalid input! Please enter valid numbers.")
except ZeroDivisionError:
    print("Cannot divide by zero! Denominator must not be 0.")
else:
    print(f"Result: {result}")
finally:
    print("Operation Complete")