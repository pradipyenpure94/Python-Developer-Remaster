"""count the words from the given input sentence"""


def count_words(text: str) -> int:
    """Return the words count from the given input text
    Args:
        text (str): input text
    Returns:
        int: words count of input text
    """
    return len(text.split())


if __name__ == "__main__":
    input_text = input("Enter a text: ")
    print(f"Words count: {count_words(input_text)}")
