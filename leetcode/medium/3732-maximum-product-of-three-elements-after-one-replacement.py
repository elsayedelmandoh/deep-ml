from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = sorted((abs(x) for x in nums), reverse=True)
        return a[0] * a[1] * 100000
