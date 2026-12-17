"""11. Container With Most Water
LeetCode - Medium

Given an array height of n integers, where each index is a vertical line from
(i, 0) to (i, height[i]), find the two lines that together with the x-axis hold
the most water, and return that maximum area.

Approach: two pointers, one at each end. The area is the shorter line times the
distance between them, so moving the shorter pointer inward is the only move that
can find a larger area. Keep the best seen while the pointers close.
"""

from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        i, j, best = 0, len(height) - 1, 0
        while i < j:
            h = height[i] if height[i] < height[j] else height[j]
            area = h * (j - i)
            if area > best:
                best = area
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        return best
