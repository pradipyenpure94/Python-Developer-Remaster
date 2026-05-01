"""swap two variables"""


def swap_variables(num1: int, num2: int) -> tuple[int, int]:
    """swap two variables
    Args:
        num1 (int): integer number
        num2 (int): integer number
    Returns:
        tuple[int, int]: swapped values (num1, num2)"""
    return num2, num1


if __name__ == "__main__":
    try:
        number1 = int(input("Enter a num1: "))
        number2 = int(input("Enter a num2: "))
        number1, number2 = swap_variables(number1, number2)
        print(f"number1: {number1}, number2: {number2}")
    except ValueError:
        print("Invalid input!Please enter an integer.")
