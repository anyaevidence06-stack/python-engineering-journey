"""Small recursion warm-ups I wrote while learning how base cases work.

Source: my own practice files (archive: Python/Learning/Recursion-04, -06 and -07).
Changes from my original: three files combined into one, and the example calls
moved under `if __name__ == "__main__":`. The logic is unchanged.
"""


def sum_number(n):
    """Add up every whole number from n down to 1."""
    if n == 0:
        return 0
    return n + sum_number(n - 1)


def count_char(word):
    """Count the characters in a word without using len()."""
    if word == "":
        return 0
    return 1 + count_char(word[1:])


def reverse_char(n):
    """Reverse a string: reverse the rest, then put the first letter at the end."""
    if len(n) <= 1:
        return n
    return reverse_char(n[1:]) + n[0]


if __name__ == "__main__":
    print(sum_number(5))
    print(count_char("Evidence"))
    print(reverse_char("Bless"))
