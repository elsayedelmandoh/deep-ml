"""88. Merge Sorted Array
LeetCode - Easy

nums1 and nums2 are both sorted in non-decreasing order, with m real elements in
nums1 and n in nums2, and nums1 has room for both. Merge nums2 into nums1 in
place, still sorted.

Approach: fill nums1 from the back, comparing the largest value still unread in
each array and placing the bigger one at the end. Working backwards means the
values that have not been read yet are never overwritten.
"""

from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i, j, k = m - 1, n - 1, m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1
