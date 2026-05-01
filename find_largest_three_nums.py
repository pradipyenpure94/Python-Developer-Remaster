    """Find largest three numbers"""


    def find_largest_number(num1: int, num2: int, num3: int) -> int:
        """Return the largest number
        Args:
            num1 (int): first number
            num2 (int): second number
            num3 (int): third number
        Returns:
            int: largest integer number."""
        if num1 >= num2 and num1 >= num3:
            return num1
        elif num2 >= num3 and num2 >= num1:
            return num2
        else:
            return num3



    if __name__ == "__main__":
        try:
            a = int(input("Enter a num1: "))
            b = int(input("Enter a num2: "))
            c = int(input("Enter a num3: "))
            print(f"Largest number: {find_largest_number(a, b, c)}")
        except ValueError:
            print("Invalid input! Please enter an integer.")
