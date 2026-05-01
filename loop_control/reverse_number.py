"""Reverse a number"""


def reverse_number(number: int) -> int:
    """Reverse a number
    Args:
        number (int): integer number
    Returns:
        int: reverse number"""
    sign = -1 if number < 0 else 1
    temp = abs(number)
    rev = 0
    while temp > 0:
        rev = rev * 10 + temp % 10
        temp //= 10
    return rev * sign


if __name__== "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Reversed number: {reverse_number(num)}")
    except ValueError:
        print("Invalid input! Please enter integer number")
