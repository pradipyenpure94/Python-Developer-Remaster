"""find common elements in two lists"""

from typing import TypeVar
T = TypeVar("T")

def find_common_elements(list1: list[T], list2: list[T]) -> list[T]:
    """Fint the common elements in two lists
    Args:
        list1 (list[T]): items in list1
        list2 (list[T]): items in list2
    Returns:
        list[T]: common elements in two lists
    """
    set2 = set(list2)
    return [item for item in list1 if item in set2]


if __name__ == "__main__":
    prime = [2, 3, 5, 7]
    even = [2, 6, 4, 8]
    print(f"Common elements: {find_common_elements(prime, even)}")
