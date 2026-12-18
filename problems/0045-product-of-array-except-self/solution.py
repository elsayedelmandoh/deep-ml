"""238. Product of Array Except Self
LeetCode - Medium

Given an integer array nums, return an array where answer[i] is the product of
every element of nums except nums[i], without using division and in O(n) time.

Approach: two passes. The first writes into each position the product of
everything to its left; the second multiplies in the product of everything to its
right, so every position ends up with both sides and neither itself.
"""

from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out = [1] * n
        left = 1
        for i in range(n):
            out[i] = left
            left *= nums[i]
        right = 1
        for i in range(n - 1, -1, -1):
            out[i] *= right
            right *= nums[i]
        return out
