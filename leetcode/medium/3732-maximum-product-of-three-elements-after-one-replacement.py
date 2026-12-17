"""3732. Maximum Product of Three Elements After One Replacement
LeetCode - Medium

You must replace exactly one element of nums with any integer from -10^5 to 10^5,
and then take the product of three elements. Return the largest product possible.

Approach: the replacement is worth making as large as it can be, 10^5, and the
other two factors are best taken from the largest magnitudes in the array, so the
absolute values are sorted descending and the top two multiplied by 10^5.
"""

from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = sorted((abs(x) for x in nums), reverse=True)
        return a[0] * a[1] * 100000
