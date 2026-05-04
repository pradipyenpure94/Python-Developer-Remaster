"""Remove spaces from string"""


def remove_spaces_from_string(text: str) -> str:
    """Remove spaces from string
    Args:
        text (str): input text
    Returns:
        str: remove spaces from string
    """
    return "".join(text.split())


if __name__ == "__main__":
    input_text = input("Enter a string: ")
    print(f"Result: {remove_spaces_from_string(input_text)}")
