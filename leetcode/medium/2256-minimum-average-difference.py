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
