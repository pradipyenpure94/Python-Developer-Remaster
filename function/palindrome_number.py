"""check palindrome number"""


def reverse_number(number: int)-> int:
    """Return the reverse number
    Args:
        number (int): number
    Returns:
        int: reversed number
    """
    sign = -1 if number < 0 else 1
    temp = abs(number)
    rev = 0
    while temp > 0:
        rev = rev * 10 + temp % 10
        temp //= 10
    return rev * sign

def is_palindrome_number(number: int) -> bool:
    """check if palindrome number
    Args:
        number (int): input number
    Returns:
        bool: True if palindrome number othwerwise False"""
    return number == reverse_number(number)


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        if is_palindrome_number(num):
            print(f"{num} is palindrome number")
        else:
            print(f"{num} is not palindrome number")
    except ValueError:
        print("Invalid input! Please enter an integer")
