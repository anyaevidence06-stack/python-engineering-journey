import unittest

from helpers import printed_lines, use_folder

use_folder("problem-solving")

from closest_to_zero import closest_to_zero  # noqa: E402
from fizzbuzz import (  # noqa: E402
    fizzbuzz_counters,
    fizzbuzz_counters_build,
    fizzbuzz_division,
    fizzbuzz_next_multiple,
)
from reverse_words import reverse  # noqa: E402

FIRST_FIFTEEN = [
    "1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8",
    "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz",
]


def expected_fizzbuzz(start, stop):
    """A plain reference version, written only for the tests (it uses %)."""
    out = []
    for i in range(start, stop + 1):
        word = ("Fizz" if i % 3 == 0 else "") + ("Buzz" if i % 5 == 0 else "")
        out.append(word or str(i))
    return out


class TestFizzBuzz(unittest.TestCase):
    def test_counters(self):
        self.assertEqual(fizzbuzz_counters(15), FIRST_FIFTEEN)

    def test_counters_build(self):
        self.assertEqual(fizzbuzz_counters_build(15), FIRST_FIFTEEN)

    def test_next_multiple(self):
        self.assertEqual(printed_lines(fizzbuzz_next_multiple, 15), FIRST_FIFTEEN)

    def test_division(self):
        self.assertEqual(printed_lines(fizzbuzz_division, 1, 15), FIRST_FIFTEEN)

    def test_all_four_agree_up_to_100(self):
        expected = expected_fizzbuzz(1, 100)
        self.assertEqual(fizzbuzz_counters(100), expected)
        self.assertEqual(fizzbuzz_counters_build(100), expected)
        self.assertEqual(printed_lines(fizzbuzz_next_multiple, 100), expected)
        self.assertEqual(printed_lines(fizzbuzz_division, 1, 100), expected)

    def test_division_with_a_start_number(self):
        self.assertEqual(printed_lines(fizzbuzz_division, 9, 15), expected_fizzbuzz(9, 15))

    def test_zero_length(self):
        self.assertEqual(fizzbuzz_counters(0), [])
        self.assertEqual(fizzbuzz_counters_build(0), [])


class TestClosestToZero(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(closest_to_zero([-4, -2, 1, 4, 8]), 1)
        self.assertEqual(closest_to_zero([-15, -2, 4, 9, 2]), 2)

    def test_tie_goes_to_the_positive_number(self):
        self.assertEqual(closest_to_zero([2, -1, 1]), 1)
        self.assertEqual(closest_to_zero([-1, 1]), 1)

    def test_zero_and_single_values(self):
        self.assertEqual(closest_to_zero([5, 0, -5]), 0)
        self.assertEqual(closest_to_zero([-7]), -7)


class TestReverseWords(unittest.TestCase):
    def test_reverses_word_order(self):
        self.assertEqual(reverse("hello world").strip(), "world hello")
        self.assertEqual(reverse("one step at a time").strip(), "time a at step one")

    def test_extra_spaces_are_ignored(self):
        self.assertEqual(reverse("  spaced   out  ").strip(), "out spaced")

    def test_leaves_a_trailing_space(self):
        # A known limitation (see problem-solving/NOTES.md).
        self.assertEqual(reverse("hello world"), "world hello ")


if __name__ == "__main__":
    unittest.main()
