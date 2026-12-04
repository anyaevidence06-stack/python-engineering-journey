"""FizzBuzz without using the remainder operator (%), solved four different ways.

For each number: print "Fizz" if it's a multiple of 3, "Buzz" if it's a multiple
of 5, "FizzBuzz" if it's both, otherwise the number itself.

Challenge I set myself: don't use %.

Source: my own practice file (archive: Python/HackerRank/fizzbuzz.py), where I'd
written all four attempts and commented out the older ones.
Changes from my original: the three older attempts are restored as working
functions so they can be compared; the input() prompts moved under
`if __name__ == "__main__":`. The logic of each version is unchanged.
"""


def fizzbuzz_counters(n):
    """Attempt 1: keep two counters that reset when they reach 3 and 5."""
    count_3 = 0
    count_5 = 0
    res = []
    for i in range(1, n + 1):
        count_3 += 1
        count_5 += 1
        if count_3 == 3 and count_5 == 5:
            res.append("FizzBuzz")
            count_3 = 0
            count_5 = 0
        elif count_3 == 3:
            res.append("Fizz")
            count_3 = 0
        elif count_5 == 5:
            res.append("Buzz")
            count_5 = 0
        else:
            res.append(str(i))
    return res


def fizzbuzz_counters_build(n):
    """Attempt 2: same counters, but build the word up so FizzBuzz needs no special case."""
    count_3 = 0
    count_5 = 0
    ans = []
    for i in range(1, n + 1):
        res = ""
        count_3 += 1
        count_5 += 1
        if count_3 == 3:
            res += "Fizz"
            count_3 = 0
        if count_5 == 5:
            res += "Buzz"
            count_5 = 0
        if res == "":
            res += str(i)
        ans.append(res)
    return ans


def fizzbuzz_next_multiple(n):
    """Attempt 3: track the next multiple of 3 and of 5 instead of counting."""
    next_3 = 3
    next_5 = 5
    for i in range(1, n + 1):
        res = ""
        if i == next_3:
            res += "Fizz"
            next_3 += 3
        if i == next_5:
            res += "Buzz"
            next_5 += 5
        if res == "":
            res = str(i)
        print(res)


def fizzbuzz_division(start, stop):
    """Attempt 4: divide and check whether the answer is a whole number."""
    for i in range(start, stop + 1):
        res = ""
        if (i / 3).is_integer():
            res += "Fizz"
        if (i / 5).is_integer():
            res += "Buzz"
        if res == "":
            res += str(i)
        print(res)


if __name__ == "__main__":
    start = int(input("Give me a start number:"))
    stop = int(input("Give me a stop number:"))
    fizzbuzz_division(start, stop)
