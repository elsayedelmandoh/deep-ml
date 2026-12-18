"""217. Contains Duplicate
LeetCode - Easy

Given an integer array nums, return true if any value appears at least twice in
the array, and false if every element is distinct.

Approach: compare the length of the array with the length of its set. A shorter
set means at least one value repeated.
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) != len(nums)
