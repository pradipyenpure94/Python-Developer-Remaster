"""Arithmetic operators"""


while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Floor Division")
    print("6. Modulus (remainder)")
    print("7. Power")
    print("8. Exit")

    choice = input("Enter your choice? (1-8): ")

    if choice == "8":
        print("Exit from operations!")
        break

    elif choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Invalid choice! Please enter a valid choice (1-8)")
        continue

    try:
        num1 = float(input("Enter num1: "))
        num2 = float(input("Enter num2: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if choice == "1":
        print(f"Add: {num1 + num2}")
    elif choice == "2":
        print(f"Sub: {num1 - num2}")
    elif choice == "3":
        print(f"Mul: {num1 * num2}")
    elif choice in ["4", "5", "6"] and num2 == 0:
        print("Error: Division by zero!")
    elif choice == "4":
        print(f"Div: {num1 / num2:.2f}")
    elif choice == "5":
        print(f"Floor Div: {num1 // num2}")
    elif choice == "6":
        print(f"Modulus (remainder): {num1 % num2}")
    elif choice == "7":
        print(f"Power: {num1 ** num2}")
