"""2295. Replace Elements in an Array
LeetCode - Medium

nums holds n distinct positive integers. Each operation replaces the value
operations[i][0] with operations[i][1], which is guaranteed not to be in the
array at that moment. Return the array after all the operations.

Approach: keep a map from value to index. Each operation becomes one lookup, one
in-place write and one map update, instead of a search through the array.
"""

from typing import List


class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {v: i for i, v in enumerate(nums)}
        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i
        return nums
