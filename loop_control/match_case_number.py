"""match case"""

try:
    number = int(input("Enter a number: "))

    match number:
        case number if number > 0:
            print("Positive number")
        case number if number < 0:
            print("Negative number")
        case number if number == 0:
            print("Zero number")
except ValueError:
    print("Invalid input! Please enter an integer.")
