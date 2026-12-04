"""Reverse the order of the words in a sentence.

Source: my own practice file (archive: Python/Learning/reverse.py).
Changes from my original: the example sentence changed, and the call moved
under `if __name__ == "__main__":`. The logic is unchanged.
"""


def reverse(words):
    words = words.split()
    reverse_word = ""
    for word in words:
        reverse_word = word + " " + reverse_word
    return reverse_word


if __name__ == "__main__":
    print(reverse("learning one step at a time"))
