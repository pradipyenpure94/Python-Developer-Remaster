"""check divisibility by 5 and 11"""


def check_div_by_5_and_11(number: int) -> bool:
    """check divisibility by 5 and 11 numbers"""
    if number % 5 == 0 and number % 11 == 0:
        return True
    return False


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        print(f"Result: {check_div_by_5_and_11(num)}")
    except ValueError:
        print("Invalid input! Please enter an integer.")
