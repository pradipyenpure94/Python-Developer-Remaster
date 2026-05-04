"""Palindrome string"""

from reverse_string import reverse_string


def is_palindrome_string(text: str) -> bool:
    """Check if string is palindrome or not
    Args:
        text (str): input string
    Returns:
        bool: True if string is palindrome otherwise False"""
    return text.casefold() == reverse_string(text).casefold()


if __name__ == "__main__":
    input_text = input("Enter a text: ")
    if is_palindrome_string(input_text):
        print("String is palindrome.")
    else:
        print("String is not palindrome.")
