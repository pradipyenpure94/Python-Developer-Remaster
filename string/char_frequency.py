"""Find character frequency"""


def char_frequency(text: str) -> dict[str, int]:
    """Returns the character frequency of text
    text: input text
    dict[str, int]: character frequency of text
    """
    freq = {}
    for char in text:
        if char.isalnum():
            freq[char] = freq.get(char, 0) + 1
    return freq


if __name__ == "__main__":
    input_text = input("Enter a text: ")
    print(f"Frequency: {char_frequency(input_text)}")
