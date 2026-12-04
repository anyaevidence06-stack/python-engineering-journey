"""Factorial, written two ways: with a loop and with recursion.

n! is n * (n - 1) * ... * 1, and 0! is 1.

Source: my own practice file (archive: Python/HackerRank/Factorial.py).
Changes from my original: the example call moved under `if __name__ == "__main__":`
and a commented-out alternative loop removed. The logic is unchanged.
"""


def factorial(n):
    """Iterative version: multiply from n down to 1."""
    if n < 0:
        return "Invalid number"
    elif n == 0 or n == 1:
        return 1
    else:
        product = 1
        for i in range(n, 0, -1):
            product *= i
        return product


def rec_fact(n):
    """Recursive version: n! = n * (n - 1)!"""
    if n < 0:
        return "Invalid number"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * rec_fact(n - 1)


if __name__ == "__main__":
    print(factorial(5))
    print(rec_fact(5))
    print(factorial(-5))
