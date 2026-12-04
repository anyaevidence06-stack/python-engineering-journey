import unittest

from helpers import use_folder

use_folder("recursion")

from factorial import factorial, rec_fact  # noqa: E402
from palindrome import is_palindrome, rec_is_palindrome, reverse_word  # noqa: E402
from warmups import count_char, reverse_char, sum_number  # noqa: E402


class TestFactorial(unittest.TestCase):
    def test_both_versions_agree(self):
        for n in range(0, 11):
            self.assertEqual(factorial(n), rec_fact(n))

    def test_known_values(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        self.assertEqual(factorial(5), 120)
        self.assertEqual(rec_fact(6), 720)

    def test_negative_numbers(self):
        # Returns a message rather than raising an error (see recursion/NOTES.md).
        self.assertEqual(factorial(-3), "Invalid number")
        self.assertEqual(rec_fact(-3), "Invalid number")


class TestPalindrome(unittest.TestCase):
    cases = {
        "racecar": True,
        "HANNAH": True,
        "abba": True,
        "a": True,
        "": True,
        "racar": True,
        "python": False,
        "ab": False,
    }

    def test_two_pointer_version(self):
        for word, expected in self.cases.items():
            with self.subTest(word=word):
                self.assertEqual(is_palindrome(word), expected)

    def test_recursive_version(self):
        for word, expected in self.cases.items():
            with self.subTest(word=word):
                self.assertEqual(rec_is_palindrome(word), expected)

    def test_capital_letters_matter(self):
        self.assertFalse(is_palindrome("Racecar"))
        self.assertFalse(rec_is_palindrome("Racecar"))

    def test_reverse_word(self):
        self.assertEqual(reverse_word("PYTHON"), "NOHTYP")
        self.assertEqual(reverse_word("a"), "a")
        self.assertEqual(reverse_word(""), "")


class TestWarmups(unittest.TestCase):
    def test_sum_number(self):
        self.assertEqual(sum_number(0), 0)
        self.assertEqual(sum_number(1), 1)
        self.assertEqual(sum_number(5), 15)
        self.assertEqual(sum_number(100), 5050)

    def test_count_char(self):
        self.assertEqual(count_char(""), 0)
        self.assertEqual(count_char("Evidence"), 8)

    def test_reverse_char(self):
        self.assertEqual(reverse_char("Bless"), "sselB")
        self.assertEqual(reverse_char("x"), "x")
        self.assertEqual(reverse_char(""), "")


if __name__ == "__main__":
    unittest.main()
