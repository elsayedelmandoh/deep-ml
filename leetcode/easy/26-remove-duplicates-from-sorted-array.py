"""26. Remove Duplicates from Sorted Array
LeetCode - Easy

The array nums is sorted in non-decreasing order. Remove the duplicates in place
so that the first k elements are the distinct values in their original order, and
return k.

Approach: one read pointer and one write pointer. A value is copied forward only
when it differs from the last value written, so the distinct values end up packed
at the front of the array.
"""

from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        k = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[k - 1]:
                nums[k] = nums[i]
                k += 1
        return k
