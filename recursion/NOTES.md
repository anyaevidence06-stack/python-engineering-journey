# Recursion

Every recursive function here answers two questions: *what's the smallest version I can answer straight away* (the base case), and *how do I make the problem one step smaller* (the recursive step)?

## Solutions

| File | Function | What it does | Time | Extra space |
|---|---|---|---|---|
| `warmups.py` | `sum_number(n)` | Adds n + (n-1) + … + 1 | O(n) | O(n) call stack |
| `warmups.py` | `count_char(word)` | Counts characters without `len()` | O(n²)* | O(n²)* |
| `warmups.py` | `reverse_char(s)` | Reverses a string | O(n²)* | O(n²)* |
| `factorial.py` | `factorial(n)` | n!, with a loop | O(n) | O(1) |
| `factorial.py` | `rec_fact(n)` | n!, recursively | O(n) | O(n) call stack |
| `palindrome.py` | `is_palindrome(word)` | Two pointers moving inwards | O(n) | O(1) |
| `palindrome.py` | `rec_is_palindrome(word)` | Compares the ends, recurses on the middle | O(n²)* | O(n²)* |
| `palindrome.py` | `reverse_word(word)` | Builds the reversed word with a loop | O(n) to O(n²)† | O(n) |

\* Each call makes a new, shorter copy of the string with slicing (`word[1:]`), so the copies add up to about n²/2 characters.
† Strings can't be changed in place, so `+=` may copy the whole string each time. CPython often optimises this, but you can't count on it.

## Comparisons I wrote

**Loop vs recursion: factorial.** Both give the same answers (a test checks 0 to 10). The loop is the better choice here: it uses constant memory, while the recursive version adds a stack frame for every number and would hit Python's recursion limit (about 1000) for large n.

**Two pointers vs recursion: palindrome.** The two-pointer version only moves two index numbers, so it never copies the word. The recursive version is shorter to read, but slicing copies the string on every call, so shorter isn't the same as more efficient.

## What I learned

The last three come from the study notes I kept alongside `palindrome.py`.


- **Base case first.** Every function here starts by handling the smallest input (`""`, `0`, one letter). Without it, the function never stops.
- **Early return.** In `is_palindrome`, I return `False` the moment two letters don't match. I don't put `else: return True` inside the loop, because that would stop after checking only the first pair.
- **Pointers are just index numbers.** `left_index = 0` and `right_index = len(word) - 1`, then move them towards each other.
- **The order of concatenation matters.** `reverse_char(s[1:]) + s[0]` puts the first letter at the *end*. That one detail is the whole trick.

## Still developing

- `factorial` and `rec_fact` return the text `"Invalid number"` for negative input. Raising a `ValueError` would be better, because a caller can't accidentally treat the message as a number.
- The recursive palindrome could pass index numbers instead of slicing, to avoid copying the string.
- The palindrome checks are case-sensitive: `"Racecar"` isn't counted as a palindrome.
