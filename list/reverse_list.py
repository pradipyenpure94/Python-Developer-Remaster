"""Reverse List"""

from typing import TypeVar
T = TypeVar("T")


def reverse_list(lst: list[T]) -> list[T]:
    """Reverse List
    Args:
        lst: list[T] : list of elements
    Returns:
        list[T] : reversed list
    """
    reversed_list = []
    for index in range(len(lst) - 1, -1, -1):
        reversed_list.append(lst[index])
    return reversed_list


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6]
    print(f"Numbers: {numbers}")
    print(f"Reversed List: {reverse_list(numbers)}")
