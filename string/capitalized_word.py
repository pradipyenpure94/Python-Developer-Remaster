"""capitalize first letter of each word"""


def capitalize_word(text: str) -> str:
    """Return the capitalize of first letter of each word
    Args:
        text (str): input text
    Returns:
        str: capitalized of first letter of each word
    """
    return " ".join(word.capitalize() for word in text.split())


if __name__ == "__main__":
    input_text = input("Enter a input text: ")
    print(f"Result: {capitalize_word(input_text)}")
