"""Count how many times each character appears in a string, using a dictionary.

Two versions: my first attempt, and the improved version that ignores
capital letters and spaces.

Source: my own practice file (archive: Python/Learning/Frequency.py).
Changes from my original: my first attempt was commented out, so it's restored
here as `char_frequency` to show the comparison. The example call moved under
`if __name__ == "__main__":`. The logic is unchanged.
"""


def char_frequency(word):
    """First attempt: counts every character exactly as it appears."""
    count = {}
    for char in word:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    return count


def char_count(words):
    """Improved: ignores capital letters, spaces at the ends and spaces inside."""
    word = words.strip().lower().replace(" ", "")
    count = {}
    for char in word:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    return count


if __name__ == "__main__":
    print(char_frequency("hello"))
    print(char_count("HeLLLlllLLLo"))
