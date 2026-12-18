"""704. Binary Search
LeetCode - Easy

Given an array of integers nums sorted in ascending order and a target, return
the index of the target if it exists, otherwise -1, in O(log n) time.

Approach: halve the search range at every step, comparing the middle value with
the target, until the range is empty.
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1
