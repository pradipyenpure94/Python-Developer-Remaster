"""celsius to fahrenheit"""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Return the celsius to fahrenheit conversion
    Args:
        celsius (float): temperature in celsius
    Returns:
        float: fahrenheit"""
    return celsius * 9/5 + 32


if __name__ == "__main__":
    try:
        celsius = float(input("Enter a temperature in celsius: "))
        print(f"Celsius to Farenheit conversion: {celsius_to_fahrenheit(celsius)}")
    except ValueError:
        print("Invalid input! Please enter a number")
