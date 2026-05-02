"""Function to find second largest in list"""


def find_second_largest(numbers: list[int]) -> int:
    """find the second largest number
    Args:
        numbers list[int]: input number list
    Returns:
        int: second largest number or []"""
    if not numbers or len(set(numbers)) < 2:
        return []
    first = second = float('-inf')
    for number in numbers:
        if number > first:
            second = first
            first = number
        elif number > second and number != first:
            second = number
    return second


if __name__ == "__main__":
    nums = [1, 2, 34, 55, 6]
    nums = [2,2]
    print(f"Second Largest: {find_second_largest(nums)}")
