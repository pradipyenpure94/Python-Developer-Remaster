"""find largest numbers in List"""


def find_max_number(lst: list[int]) -> int | None:
    """Return the largest number in list
    Args:
        lst list[int]: numbers list
    Returns:
        int | None: max number, None if list is empty
    """
    if not lst:
        return None
    max_num = lst[0]
    for num in lst[1:]:
        if num > max_num:
            max_num = num
    return max_num


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6]
    print(f"Largest number: {find_max_number(nums)}")
