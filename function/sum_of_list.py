"""Function to find sum of list"""


def sum_of_list(lst: list[int]) -> int:
    """Returns the sum of list
    Args:
        lst lst[int]: numbers list
    Returns:
        int: integer number
    """
    total = 0
    for num in lst:
        total += num
    return total


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6]
    print(f"Sum of list: {sum_of_list(numbers)}")
