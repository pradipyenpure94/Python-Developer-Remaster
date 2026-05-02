"""Fibonacci using function"""

from typing import Generator

def fibonacci(number: int) -> Generator[int]:
    """Generate fibonacci number upto given count
    Args:
        number (int): number of terms
    Yields:
        Generator[int]: next fibonacci number
    """
    a, b = 0, 1
    for _ in range(number):
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Fibonacci numbers: {list(fibonacci(num))}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
