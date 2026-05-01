"""Multiplication table"""


def multiplication_table(number: int, upto: int=11) -> None:
    """Returns the multiplication table
    Args:
        number (int): integer number
        upto (int): integer number
    Returns:
        None: number multiplication table"""
    for i in range(1, upto):
        print(f"{number} X {i} = {number * i}")


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Multiplication table of {num}: ")
        multiplication_table(num)
    except ValueError:
        print("Invalid input! Please enter an integer.")
