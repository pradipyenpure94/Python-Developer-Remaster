"""Comparision operators"""


while True:
    print("1. Equal to (==)")
    print("2. Not Equal to (!=)")
    print("3. Greater than (>)")
    print("4. Greater than Equal to (>=)")
    print("5. Less than (<)")
    print("6. Less than Equal to (<=)")
    print("7. Exit from operations")

    choice = input("Enter your choice? ")

    if choice == "7":
        print("Exit from operations!")
        break
    elif choice not in {"1", "2", "3", "4", "5", "6"}:
        print("Invalid choice! Please enter valid choice (1-7)")
        continue

    try:
        num1 = int(input("Enter a num1: "))
        num2 = int(input("Enter a num2: "))
    except ValueError:
        print("Invalid input! Please enter a integer.")
        continue

    if choice == "1":
        print(f"Result: {num1 == num2}")
    elif choice == "2":
        print(f"Result: {num1 != num2}")
    elif choice == "3":
        print(f"Result: {num1 > num2}")
    elif choice == "4":
        print(f"Result: {num1 >= num2}")
    elif choice == "5":
        print(f"Result: {num1 < num2}")
    elif choice == "6":
        print(f"Result: {num1 <= num2}")
