# Python Engineering Journey

![Tests](https://github.com/anyaevidence06-stack/python-engineering-journey/actions/workflows/tests.yml/badge.svg)

I'm Evidence, a Computer Science student at MIVA Open University and a fellow on the Learn2Earn (Talent Nation) Full-Stack AI Engineering track. This repository collects Python solutions I wrote while learning, organised by topic. Each topic has tests, time and space complexity, comparisons where I solved a problem more than one way, and an honest list of what I'd still improve.

## Topics

| Topic | Solutions | Highlights | Notes |
|---|---|---|---|
| [Recursion](recursion/) | 8 functions | Factorial with a loop vs recursion; palindrome with two pointers vs recursion | [NOTES](recursion/NOTES.md) |
| [Hash maps](hash-maps/) | 4 functions | Character counting, first vs improved version; first unique character | [NOTES](hash-maps/NOTES.md) |
| [Problem solving](problem-solving/) | 6 functions | FizzBuzz four ways without `%`; LeetCode 2239 | [NOTES](problem-solving/NOTES.md) |

Each folder's `NOTES.md` explains my approach, gives the complexity of every solution, says what I learned and lists what's still developing.

## Worth a look

- **[FizzBuzz, four ways](problem-solving/fizzbuzz.py):** solved without the `%` operator, using counters, string building, "next multiple" tracking and division. A test checks that all four agree from 1 to 100.
- **[Two palindrome checks](recursion/palindrome.py):** an O(n) two-pointer loop next to a recursive version, and why the shorter one is the less efficient one.
- **[Character frequency, before and after](hash-maps/char_frequency.py):** my first attempt, and the version that actually met the requirement.

## Running the code

You need Python 3.10 or newer. Nothing needs installing.

```bash
git clone https://github.com/anyaevidence06-stack/python-engineering-journey.git
cd python-engineering-journey
python problem-solving/closest_to_zero.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

There are 33 tests, covering normal cases, edge cases (empty strings, zero, single items, ties) and the known limitations listed in each `NOTES.md`. They run automatically on every push through GitHub Actions.

## Still developing

I'd rather show what I'm still working on than hide it. Each `NOTES.md` has a "Still developing" section. The main items:

- Raising errors instead of returning messages for invalid input (factorial, isogram)
- Making the isogram check O(n) with a set
- Fixing the lowercase answer in `first_unique` and the trailing space in `reverse`

More topics are coming: decorators and closures, algorithmic complexity, dynamic programming and practical Python projects. Some of that work comes from my fellowship, and I'm confirming I'm allowed to publish it first.

## How this repository was prepared

- **The solutions are my own code** from my private learning archive. Each file says where it came from and what changed, which is only layout: example calls moved under `if __name__ == "__main__":` and commented-out code removed or restored. The logic of every solution is unchanged.
- **Problem descriptions are in my own words.** The one problem from a public platform links to the original instead of copying it.
- **The tests, notes and repository structure** were prepared in December 2026 with help from an AI assistant (Claude).

## Sources

- [LeetCode 2239: Find Closest Number to Zero](https://leetcode.com/problems/find-closest-number-to-zero/)
- FizzBuzz, factorial, palindrome, isogram and character-frequency problems are classic exercises. Their descriptions here are my own.

## Learning log

See [LEARNING_LOG.md](LEARNING_LOG.md) for how my programming has developed, with evidence for each step.
