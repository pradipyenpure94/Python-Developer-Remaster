"""Match case"""


try:
    num1 = float(input("Enter a num1: "))
    num2 = float(input("Enter a num2: "))
    operator = input("Enter a operator (+,*,/,-): ")

    match operator:
        case "+":
            print(f"Addition: {num1 + num2}")
        case "-":
            print(f"Subtraction: {num1 - num2}")
        case "*":
            print(f"Multiplication: {num1 * num2}")
        case "/":
            print(f"Division: {num1 / num2}")
except ValueError:
    print("Invalid input! Please enter a number.")
