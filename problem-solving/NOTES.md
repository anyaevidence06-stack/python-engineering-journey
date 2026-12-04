# Problem solving

Classic problems I used to practise turning a description into working code, and to try more than one approach.

## Solutions

| File | Function | Approach | Time | Extra space |
|---|---|---|---|---|
| `fizzbuzz.py` | `fizzbuzz_counters(n)` | Two counters that reset at 3 and 5 | O(n) | O(n) list |
| `fizzbuzz.py` | `fizzbuzz_counters_build(n)` | Same counters; builds the word up | O(n) | O(n) list |
| `fizzbuzz.py` | `fizzbuzz_next_multiple(n)` | Tracks the next multiple of 3 and 5 | O(n) | O(1) |
| `fizzbuzz.py` | `fizzbuzz_division(start, stop)` | Divides and checks for a whole number | O(n) | O(1) |
| `closest_to_zero.py` | `closest_to_zero(nums)` | One pass, keeping the best so far | O(n) | O(1) |
| `reverse_words.py` | `reverse(words)` | Puts each word in front of the result | O(n²)* | O(n) |

\* Adding to the front of a string copies everything built so far.

## FizzBuzz, four ways

I set myself a rule: **no `%` operator**. That forced me to think about what "multiple of 3" really means.

1. **Counters.** Count up to 3 and 5, and reset when each is reached. My first version needed a special case for FizzBuzz, checked first.
2. **Building the word.** Same counters, but add "Fizz" and then "Buzz" to an empty string. FizzBuzz then happens on its own, with no special case.
3. **Next multiple.** Instead of counting, remember the *next* multiple of 3 (3, 6, 9…) and of 5, and move it along when it's reached.
4. **Division.** `(i / 3).is_integer()` tells me whether 3 divides i exactly. This version also accepts a start and stop number.

All four produce the same output from 1 to 100 (checked by a test).

## Closest number to zero

From [LeetCode 2239](https://leetcode.com/problems/find-closest-number-to-zero/). I keep the best answer so far, starting at infinity so any real number beats it. When two numbers are equally close, like -1 and 1, `max()` picks the positive one, which is the problem's tie-break rule.

## What I learned

- **Each FizzBuzz version uses a different idea:** resetting state, building strings, tracking a "next target" and dividing.
- **Starting a "best so far" variable at `float("inf")`** means I don't need a special case for the first item.
- **Read the tie-break rules carefully.** They're where edge cases hide.

## Still developing

- `reverse` leaves a trailing space (`"world hello "`). Building a list and using `" ".join(reversed(words))` would fix that and avoid the repeated copying.
- `fizzbuzz_division` uses floating-point division. That's fine for normal numbers, but whole-number arithmetic is safer for very large ones.
- The FizzBuzz versions don't agree on how they give results: two return a list and two print. Making them consistent would make them easier to reuse.
