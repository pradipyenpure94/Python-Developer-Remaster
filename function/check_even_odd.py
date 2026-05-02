"""check even and odd number"""


def is_even(num: int) -> bool:
    """check number is even or odd
    Args:
        num (int): integer number
    Returns:
        bool: True if number is even otherwise False"""
    return num % 2 == 0


if __name__ == "__main__":
    try:
        number = int(input("Enter a number: "))
        if is_even(number):
            print(f"{number} is an even number")
        else:
            print(f"{number} is an odd number")
    except ValueError:
        print("Invalid input! Please enter an integer.")
