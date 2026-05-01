"""sum of digits"""


def sum_of_digits(number: int) -> int:
    """Returns the sum of digits
    Args:
        number (int): integer number
    Returns:
        int: sum of digits
    """
    total = 0
    temp = abs(number)
    while temp > 0:
        digit = temp % 10
        total += digit
        temp //= 10
    return total


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Sum of digits: {sum_of_digits(num)}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
