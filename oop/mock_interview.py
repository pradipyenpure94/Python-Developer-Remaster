"""Rotate List"""

def left_rotate_list(list1: list[int], k:int) -> list[int]:
    """Rotate list by left position
    Args:
        list1 (list[int]): input list
        k (int): left position
    Returns:
        list[int]: rotated list
    """
    left = len(list1) % k
    return list1[-left:] + list1[:-left]


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    k = 4
    print(f"Left Rotation: {left_rotate_list(list1=numbers, k=k)}")
