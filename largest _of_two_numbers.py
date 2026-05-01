"""Find largest of two numbers"""


def find_largest_number(num1: int, num2: int) -> int:
    """find largest of two numbers
    Args:
        num1 (int): integer number
        num2 (int): integer number
    Returns:
        int: Return num1 if num1 > num2 else num2"""
    return num1 if num1 > num2 else num2


if __name__ == "__main__":
    try:
        number1 = int(input("Enter a number1: "))
        number2 = int(input("Enter a number2: "))
        print(f"Largest number: {find_largest_number(number1, number2)}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
