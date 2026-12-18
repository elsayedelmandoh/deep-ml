"""1. Two Sum
LeetCode - Easy

problem Two Sum

create function that give array of integers nums and intger target from class solution
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in seen:
                return [seen[complement], i]
            seen[n] = i
        return []
