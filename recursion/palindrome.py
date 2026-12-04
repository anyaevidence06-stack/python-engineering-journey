"""Palindrome checking, written two ways, plus reversing a word with a loop.

A palindrome reads the same forwards and backwards, like "racecar".

Source: my own practice file (archive: Python/HackerRank/Palindrome.py).
Changes from my original: the example calls moved under `if __name__ == "__main__":`
and my study notes moved to recursion/NOTES.md. The logic is unchanged.
"""


def is_palindrome(word):
    """Two-pointer version: compare the outside letters and move inwards."""
    if len(word) <= 1:
        return True
    left_index = 0
    right_index = len(word) - 1
    while left_index < right_index:
        if word[left_index] != word[right_index]:
            return False
        left_index += 1
        right_index -= 1
    return True


def rec_is_palindrome(word):
    """Recursive version: check the outside letters, then the middle."""
    # base case
    if len(word) <= 1:
        return True
    # recursive case
    if word[0] != word[-1]:
        return False
    else:
        return rec_is_palindrome(word[1:-1])


def reverse_word(word):
    """Build the reversed word by walking backwards from the last letter."""
    index = len(word) - 1
    reverse_word = ""
    while index >= 0:
        reverse_word += word[index]
        index -= 1
    return reverse_word


if __name__ == "__main__":
    print(is_palindrome("HANNAH"))
    print(rec_is_palindrome("racar"))
    print(reverse_word("PYTHON"))
