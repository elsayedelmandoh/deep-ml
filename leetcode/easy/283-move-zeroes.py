"""283. Move Zeroes
LeetCode - Easy

Move every zero in nums to the end while keeping the relative order of the
non-zero values, in place and without copying the array.

Approach: walk the array with a write pointer and swap each non-zero value
forward. The zeroes end up behind the write pointer in the order they appeared.
"""

from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        pos = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[pos], nums[i] = nums[i], nums[pos]
                pos += 1
