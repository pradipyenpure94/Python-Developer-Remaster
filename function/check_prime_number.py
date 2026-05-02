"""Function to check prime number"""


def is_prime_number(number: int) -> bool:
    """check prime number
    Args:
        number (int): integer number
    Returns:
        bool: True if number is prime otherwise False
    """
    if number <= 1:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Result: {is_prime_number(num)}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
