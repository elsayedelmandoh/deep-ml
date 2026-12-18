"""412. Fizz Buzz
LeetCode - Easy

Given an integer n, return a 1-indexed list of strings for the numbers 1 to n
where multiples of three read Fizz, multiples of five read Buzz, multiples of
both read FizzBuzz, and the rest read as the number itself.

Approach: one loop over 1 to n with the divisibility tests ordered from both
down to neither, appending the matching word or the number as a string.
"""

from typing import List


class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        out = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                out.append("FizzBuzz")
            elif i % 3 == 0:
                out.append("Fizz")
            elif i % 5 == 0:
                out.append("Buzz")
            else:
                out.append(str(i))
        return out
