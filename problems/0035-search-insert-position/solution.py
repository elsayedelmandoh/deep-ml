"""35. Search Insert Position
LeetCode - Easy

Given a sorted array of distinct integers and a target value, return the index of
the target if it is there, or the index where it would be inserted to keep the
array sorted.

Approach: binary search for the first position whose value is not smaller than
the target. That index is the match when the value equals the target and the
insertion point when it does not.
"""

from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo
