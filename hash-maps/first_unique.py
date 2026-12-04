"""Find the first character that appears exactly once in a string.

My plan before coding:
1. Count every character in a dictionary.
2. Go through the dictionary in order and return the first character with count 1.
3. If there isn't one, return an empty string.

Source: my own practice file (archive: Python/HackerRank/First.py).
Changes from my original: the problem statement is rewritten in my own words,
and the example call moved under `if __name__ == "__main__":`. The logic is unchanged.
"""


def first_unique(s):
    word = s.lower().strip().replace(" ", "")
    count = {}
    for char in word:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    for key in count:
        if count[key] == 1:
            return key
    return ""


if __name__ == "__main__":
    print(first_unique("aabbc"))
