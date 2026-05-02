"""function to find largest of 3 numbers"""


def find_largest(num1: int, num2: int, num3: int) -> int:
    """Find the largest number
    Args:
        num1 (int): first number
        num2 (int): second number
        num3 (int): third number
    Returns:
        int: largest number
    """
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num3 and num2 >= num1:
        return num2
    else:
        return num3


if __name__ == "__main__":
    try:
        number1 = int(input("Enter a num1: "))
        number2 = int(input("Enter a num2: "))
        number3 = int(input("Enter a num3: "))
        print(f"Largest number: {find_largest(number1, number2, number3)}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
