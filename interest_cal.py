"""simple interest calculator"""


def interest_calculator(period: int, amount: float, rate: float) -> float:
    """Calculate the simple interest amount
    Args:
        period (int): duration
        amount (float): amount
        rate (float): rate of interest
    Returns:
        float: Return the interest of amount
    """
    return (period * amount * rate) / 100


if __name__ == "__main__":
    try:
        duration = int(input("Enter a period of amount: "))
        amount = float(input("Enter a amount: "))
        rate = float(input("Enter rate of interest: "))
        print(f"SI: {interest_calculator(duration, amount, rate)}")
    except ValueError:
        print("Invalid input!")
