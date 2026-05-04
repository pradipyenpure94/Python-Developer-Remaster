"""Count vowels in a string"""


def count_vowels(text: str) -> int:
    """Returns the vowels of string
    Args:
        text (str) : input text
    Returns:
        int: count of vowels in string
    """
    return sum(1 for ch in text if ch.lower() in "aeiou")


if __name__ == "__main__":
    input_text = input("Enter a text: ")
    print(f"Count of vowels: {count_vowels(input_text)}")
