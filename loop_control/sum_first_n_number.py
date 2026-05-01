"""Sum of first N number"""


# def sum_of_first_n_number(number: int) -> int:
#     """Sum of first N numbers
#     number (int): integer number
#     int: total of first N numbers
#     """
#     total = 0
#     for i in range(1, number + 1):
#         total += i
#     return total

# def sum_of_first_n_number(number: int) -> int:
#     """Sum of first N numbers
#     number (int): integer number
#     int: total of first N numbers
#     """
#     return number * (number + 1) // 2

def sum_of_first_n_number(number: int) -> int:
    """Sum of first N numbers
    number (int): integer number
    int: total of first N numbers
    """
    i = 1
    total = 0
    while i < number + 1:
        total += i
        i += 1
    return total


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Sum of first N numbers: {sum_of_first_n_number(num)}")
    except ValueError:
        print("Invalid input! Please enter a integer.")
