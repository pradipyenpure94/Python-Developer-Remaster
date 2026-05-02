"""check armstrong number"""


def is_armstrong_number(number: int) -> bool:
    """check if number is an armstrong number
    Args:
        number (int): number
    Returns:
        bool: True if number is an armstrong number Otherwise False
    """
    if number < 0:
        return False
    power = len(str(number))
    total = 0
    temp = number
    while temp > 0:
        digit = temp % 10
        temp //= 10
        total += digit ** power
    return number == total


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        if is_armstrong_number(num):
            print(f"{num} is an Armstrong number")
        else:
            print(f"{num} is not a Armstrong number")
    except ValueError:
        print("Invalid input! Please enter an integer")
