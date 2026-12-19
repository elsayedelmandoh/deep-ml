"""LeetCode 66: Plus One (Easy).

A large integer is given as its decimal digits, most significant first,
with no leading zeroes. Increment it by one and return the new digits.

Approach: walk from the least significant digit carrying the one; the
first digit below 9 absorbs it. If every digit is 9, the result grows
by one leading digit.
"""

from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        result = list(digits)
        for i in range(len(result) - 1, -1, -1):
            if result[i] < 9:
                result[i] += 1
                return result
            result[i] = 0
        return [1] + result
