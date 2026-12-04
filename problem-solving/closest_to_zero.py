"""Find the number in a list that is closest to zero.

If a negative and a positive number are equally close (like -2 and 2), return
the larger one.

Problem: LeetCode 2239, "Find Closest Number to Zero"
https://leetcode.com/problems/find-closest-number-to-zero/

Source: my own solution (archive: Leetcode/closest_number_to_zero.py).
Changes from my original: kept only my finished function. The scratch
experiments and an unfinished second idea from the same file are left out.
The logic is unchanged.
"""


def closest_to_zero(nums):
    absolute = float("inf")
    for num in nums:
        if abs(num) < abs(absolute):
            absolute = num
        elif abs(num) == abs(absolute):
            absolute = max(num, absolute)
    return absolute


if __name__ == "__main__":
    print(closest_to_zero([-15, -2, 4, 9, 2]))
