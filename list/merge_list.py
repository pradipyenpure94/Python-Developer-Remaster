"""Merge two lists"""

from typing import TypeVar
T = TypeVar("T")

def merge_list(list1: list[T], list2: list[T]) -> list[T]:
    """Return merge list
    Args:
        list1 (list[T]): first list
        list2 (list[T]): second list
    Returns:
        list[T]: merged two lists
    """
    return [*list1, *list2]


if __name__ == "__main__":
    even = [2, 4, 6, 8]
    odd = [1, 3, 5, 7, 9]
    print(f"Merged two Lists: {merge_list(even, odd)}")
