"""Reverse string"""


def reverse_string(text: str) -> str:
    """Reverse string
    Args:
        text (str) : input string
    Returns:
        str: Reversed string
    """
    return "".join(reversed(text))


if __name__ == "__main__":
    input_text = input("Enter a string: ")
    print(f"Reversed string: {reverse_string(input_text)}")
