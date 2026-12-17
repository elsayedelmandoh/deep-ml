"""2256. Minimum Average Difference
LeetCode - Medium

For each index i, the average difference is the absolute difference between the
average of the first i + 1 elements and the average of the remaining n - i - 1
elements, both rounded down, with the average of nothing taken as 0. Return the
index with the smallest average difference, the smallest index on a tie.

Approach: one pass with a running prefix sum. The suffix sum is the total minus
the prefix, so each index's two averages and their difference are computed in
constant time.
"""

from typing import List


class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        pref = 0
        best = None
        best_i = 0
        for i, x in enumerate(nums):
            pref += x
            left = pref // (i + 1)
            right = 0 if i == n - 1 else (total - pref) // (n - i - 1)
            diff = abs(left - right)
            if best is None or diff < best:
                best = diff
                best_i = i
        return best_i
