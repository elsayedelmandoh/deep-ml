"""LeetCode 2104: Sum of Subarray Ranges (Medium).

The range of a subarray is its maximum minus its minimum; return the
sum of ranges over every contiguous subarray.

Approach: sum of subarray maximums minus sum of subarray minimums.
Each is computed in O(n) with a monotonic stack: every element
contributes its value multiplied by the number of subarrays where it
is the chosen extreme, using a strict comparison on one side and a
non-strict one on the other so duplicates are counted exactly once.
"""

from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        return self._extreme_sum(nums, want_max=True) - self._extreme_sum(
            nums, want_max=False
        )

    @staticmethod
    def _extreme_sum(nums: List[int], want_max: bool) -> int:
        n = len(nums)
        left = [0] * n
        right = [0] * n
        stack = []
        for i, value in enumerate(nums):
            while stack and (
                nums[stack[-1]] < value if want_max else nums[stack[-1]] > value
            ):
                stack.pop()
            left[i] = i - (stack[-1] if stack else -1)
            stack.append(i)
        stack.clear()
        for i in range(n - 1, -1, -1):
            value = nums[i]
            while stack and (
                nums[stack[-1]] <= value if want_max else nums[stack[-1]] >= value
            ):
                stack.pop()
            right[i] = (stack[-1] if stack else n) - i
            stack.append(i)
        return sum(value * left[i] * right[i] for i, value in enumerate(nums))
