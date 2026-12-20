filename = input("Enter filename to read: ").strip()

try:
    with open(filename, "r") as file:
        print(f"\n--- First 3 lines of '{filename}' ---")
        for i in range(3):
            line = file.readline()
            if not line:
                break
            print(f"{i + 1}: {line.rstrip()}")
except FileNotFoundError:
    print(f"Error: File '{filename}' was not found.")
except PermissionError:
    print(f"Error: Permission denied while trying to read '{filename}'.")
finally:
    print("File operation attempted.")