"""Return the longest word in sentence"""


def longest_word(sentence: str) -> str:
    """Return the longest word in sentence
    Args:
        sentence (str): input text
    Returns:
        str: longest word
    """
    words = sentence.split()
    return max(words, key=len, default="")


if __name__ == "__main__":
    text = input("Enter a text: ")
    print(f"Longest word: {longest_word(text)}")
