"""136. Single Number
LeetCode - Easy

Given a non-empty array of integers where every element appears twice except for
one, find that single one, in linear time and with constant extra space.

Approach: exclusive-or every value together. A number exclusive-ored with itself
is zero, so the pairs cancel out and what is left is the number that appears once.
"""

from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        r = 0
        for n in nums:
            r ^= n
        return r
