def check_age(age):
    if age < 1 or age > 120:
        raise ValueError("Age must be between 1 and 120")
    return age


try:
    user_input = input("Enter your age: ")
    age_value = int(user_input)
    valid_age = check_age(age_value)
    print(f"Valid age entered: {valid_age}")
except ValueError as err:
    print(f"Error: {err}")