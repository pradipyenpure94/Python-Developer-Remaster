"""Count digits"""


def count_digits(number: int) -> int:
    """Count digits in a number
    Args:
        number (int): integer number
    Returns:
        int: count of digits
    """
    if number == 0:
        return 1
    count = 0
    temp = abs(number)
    while temp > 0:
        temp //= 10
        count += 1
    return count


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Count of digits: {count_digits(num)}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
