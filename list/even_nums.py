"""find all even numbers in list"""

def get_even_numbers(numbers: list[int]) -> list[int]:
    """Return the even numbers from the given input list
    Args:
        numbers list[int]: numbers in list
    Returns:
        list[int]: even numbers list
    """
    return [number for number in numbers if number % 2 == 0]


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"Even numbers: {get_even_numbers(nums)}")
