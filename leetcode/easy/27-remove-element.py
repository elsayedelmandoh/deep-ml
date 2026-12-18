"""27. Remove Element
LeetCode - Easy

Given an integer array nums and an integer val, remove every occurrence of val in
place and return how many elements are left. The order of the remaining elements
may change.

Approach: a write pointer that only advances for values that are not val, so
every other value is copied forward over the ones being removed.
"""

from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
