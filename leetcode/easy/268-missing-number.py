"""268. Missing Number
LeetCode - Easy

Given an array nums containing n distinct numbers in the range [0, n], return
the only number in the range that is missing from the array.

Example: nums = [3, 0, 1] returns 2, nums = [0, 1] returns 2, and
nums = [9, 6, 4, 2, 3, 5, 7, 0, 1] returns 8.

Approach: the numbers 0 to n add up to n * (n + 1) / 2. Subtract the sum of the
array from that total and the difference is the missing number, in one pass and
without extra memory.

This stands in for the missing-letter exercise: that one found the missing
letter in a run of lowercase letters, which is the same "one element missing
from a sequence" question asked over characters instead of integers.
"""


from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
