"""Check whether a word is an isogram: no letter appears more than once.

Hyphens and spaces are allowed to repeat.

Source: my own practice file (archive: Python/HackerRank/isogram.py).
Changes from my original: the example calls moved under `if __name__ == "__main__":`.
The logic is unchanged.
"""


def find_isogram(word):
    word = word.lower()
    count = ""
    for char in word:
        if char in count and char != "-" and char != " ":
            return "This is not an isogram"
        else:
            count += char
    return "This is an isogram"


if __name__ == "__main__":
    print(find_isogram("Evidence"))
    print(find_isogram("B    ac-kgr-o u    nd"))
