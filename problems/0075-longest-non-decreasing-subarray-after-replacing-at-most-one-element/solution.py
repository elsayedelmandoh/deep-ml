"""3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
LeetCode - Medium

You may replace at most one element of nums with any integer. Return the length of
the longest non-decreasing subarray you can end up with.

Approach: precompute for every index how long the non-decreasing run ending there
is and how long the run starting there is. Then try each index as the element
that gets replaced and join the run on its left with the run on its right.
"""

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(max(left), max(right))

        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
