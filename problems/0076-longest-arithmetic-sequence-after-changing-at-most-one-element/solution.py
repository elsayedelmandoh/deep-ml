"""3872. Longest Arithmetic Sequence After Changing At Most One Element
LeetCode - Medium

A subarray is arithmetic when the difference between consecutive elements is the
same throughout. You may replace at most one element of nums. Return the length of
the longest arithmetic subarray possible.

Approach: precompute the arithmetic runs ending at each index and the runs
starting at each index. Then try every index as the element that changes and join
the run on its left with the run on its right.
"""

from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if i + 2 <= n - 1 and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(max(left), max(right))

        for i in range(n):
            if i - 1 >= 0:
                ans = max(ans, left[i - 1] + 1)
            if i + 1 <= n - 1:
                ans = max(ans, right[i + 1] + 1)
            if i - 1 >= 0 and i + 1 <= n - 1:
                double_diff = nums[i + 1] - nums[i - 1]
                if double_diff % 2 == 0:
                    d = double_diff // 2
                    l = left[i - 1]
                    if i - 1 >= 1 and nums[i - 1] - nums[i - 2] != d:
                        l = 1
                    r = right[i + 1]
                    if i + 1 <= n - 2 and nums[i + 2] - nums[i + 1] != d:
                        r = 1
                    ans = max(ans, l + 1 + r)

        return min(ans, n)
