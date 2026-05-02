"""function to factorial"""


def factorial_number(number: int) -> int:
    """calculate the factorial number
    Args:
        number (int): integer number
    Returns:
        int: factorial number of input number
    """
    if number == 0:
        return 1
    fact = 1
    for i in range(1, number + 1):
        fact*=i
    return fact


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Factorial of number {num} is {factorial_number(num)}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
