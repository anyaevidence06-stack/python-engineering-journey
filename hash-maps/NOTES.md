# Hash maps (dictionaries)

A Python dictionary lets me look up a key in about the same time however big it gets, on average O(1). That makes it the natural tool for counting things: one pass through the data, adding 1 to each key as I go.

## Solutions

| File | Function | What it does | Time | Extra space |
|---|---|---|---|---|
| `char_frequency.py` | `char_frequency(word)` | Counts each character exactly as written | O(n) | O(k)* |
| `char_frequency.py` | `char_count(words)` | Same, but ignores capitals and spaces | O(n) | O(k)* |
| `first_unique.py` | `first_unique(s)` | First character that appears only once | O(n) | O(k)* |
| `isogram.py` | `find_isogram(word)` | Checks that no letter repeats | O(n²) | O(n) |

\* k is the number of different characters.

## How I approached them

**Character frequency.** The task asked for a count that ignores capital letters and spaces. My first version counted characters exactly as they appeared, so `"Aa"` gave two separate counts. My second version cleans the string first (`.strip().lower().replace(" ", "")`) and then counts, which meets the requirement. Both versions are kept to show the change.

**First unique character.** I wrote a plan before coding: count everything in a dictionary, then walk through the dictionary in order and return the first character with a count of 1. This works because Python dictionaries remember the order keys were added in, so the first key with count 1 is the first unique character in the string.

**Isogram.** I remembered the letters I'd already seen in a string called `count` and checked `char in count` each time. That works, but it isn't actually a hash map: checking membership in a string scans it from the start every time.

## What I learned

- The counting pattern (`if char in count: count[char] += 1 else: count[char] = 1`) appears in all of these. Once I knew it, a whole family of problems became the same problem.
- Cleaning the input before counting keeps the counting loop simple.
- Dictionaries keep insertion order, which I relied on for `first_unique`.

## Still developing

- `first_unique` lowercases the whole string, so for `"Leetcode"` it returns `"l"` rather than `"L"`. To fix it, I'd count the lowercase letters but return the original character.
- `find_isogram` would be O(n) using a set (`seen = set()`) instead of a string.
- `find_isogram` returns a sentence rather than `True` / `False`, which makes it harder to reuse in other code.
