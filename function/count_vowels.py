"""Count vowels in a string"""


def count_vowels(text: str) -> int | None:
    """Return the count of vowels in a input string
    Args:
        text (str): input text
    Returns:
        int | None: count of vowels"""
    if not text:
        return None
    count = 0
    vowels = "aeiouAEIOU"
    for char in text:
        if char in vowels:
            count += 1
    return count


if __name__ == "__main__":
    text = input("Enter a text: ")
    print(f"Count of vowels: {count_vowels(text)}")
