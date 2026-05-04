"""sum of list"""


def sum_list(lst: list[int]) -> int:
    """Sum of list
    Args:
        lst list[int]: List of integers
    Returns:
        int: sum of all elements
    """
    total = 0
    for num in lst:
        total += num
    return total


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6]
    print(f"Numbers: {numbers}")
    print(f"Sum of List: {sum_list(numbers)}")
