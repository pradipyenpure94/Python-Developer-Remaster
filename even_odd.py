"""check even or odd"""


def is_even(num: int) -> bool:
    """check if a number is even
    Args:
        num (int): integer number
    Returns:
        bool: True if number is even otherwise False"""
    return num % 2 == 0


if __name__ == "__main__":
    try:
        number = int(input("Enter a number: "))
        if is_even(number):
            print(f"{number} is even")
        else:
            print(f"{number} is odd")
    except ValueError:
        print("Invalid input! Please enter an integer.")
