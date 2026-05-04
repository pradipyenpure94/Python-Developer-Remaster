"""Remove duplicate items from list"""


def remove_duplicates(lst: list[int, float, str]) -> list[int, float, str]:
    """Remove duplicate elements from list
    Args:
        lst list[int, float, str]: list of elements
    Returns:
        list[int, float, str]: unique elements of list
    """
    return list(dict.fromkeys(lst))


if __name__ == "__main__":
    numbers = [1, 2, 3, 1, 23, 23.5, 45.8, 23.5, "one", "two", "one"]
    print(f"Numbers: {numbers}")
    print(f"Unique items: {remove_duplicates(numbers)}")
