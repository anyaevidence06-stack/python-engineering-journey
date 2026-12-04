import unittest

from helpers import use_folder

use_folder("hash-maps")

from char_frequency import char_count, char_frequency  # noqa: E402
from first_unique import first_unique  # noqa: E402
from isogram import find_isogram  # noqa: E402


class TestCharFrequency(unittest.TestCase):
    def test_first_attempt_counts_exactly(self):
        self.assertEqual(char_frequency("hello"), {"h": 1, "e": 1, "l": 2, "o": 1})
        self.assertEqual(char_frequency(""), {})

    def test_first_attempt_treats_capitals_and_spaces_as_different(self):
        self.assertEqual(char_frequency("Aa a"), {"A": 1, "a": 2, " ": 1})

    def test_improved_version_ignores_capitals_and_spaces(self):
        self.assertEqual(char_count("Aa a"), {"a": 3})
        self.assertEqual(char_count("HeLLLlllLLLo"), {"h": 1, "e": 1, "l": 9, "o": 1})
        self.assertEqual(char_count("   "), {})


class TestFirstUnique(unittest.TestCase):
    def test_finds_first_unique(self):
        self.assertEqual(first_unique("aabbc"), "c")
        self.assertEqual(first_unique("swiss"), "w")

    def test_no_unique_character(self):
        self.assertEqual(first_unique("aabbcc"), "")
        self.assertEqual(first_unique(""), "")

    def test_ignores_case_and_spaces(self):
        self.assertEqual(first_unique("Dadar"), "r")
        self.assertEqual(first_unique("a b a"), "b")

    def test_answer_comes_back_lowercase(self):
        # A known limitation: "Leetcode" gives "l", not "L" (see hash-maps/NOTES.md).
        self.assertEqual(first_unique("Leetcode"), "l")


class TestIsogram(unittest.TestCase):
    def test_isograms(self):
        self.assertEqual(find_isogram("lumberjacks"), "This is an isogram")
        self.assertEqual(find_isogram(""), "This is an isogram")

    def test_not_isograms(self):
        self.assertEqual(find_isogram("Evidence"), "This is not an isogram")
        self.assertEqual(find_isogram("Alpha"), "This is not an isogram")

    def test_hyphens_and_spaces_may_repeat(self):
        self.assertEqual(find_isogram("six-year-old"), "This is an isogram")
        self.assertEqual(find_isogram("B    ac-kgr-o u    nd"), "This is an isogram")


if __name__ == "__main__":
    unittest.main()
