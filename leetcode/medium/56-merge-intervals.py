"""56. Merge Intervals
LeetCode - Medium

Given an array of intervals, merge all the overlapping ones and return the
non-overlapping intervals that cover every input interval.

Approach: sort the intervals by start, then sweep. An interval that starts inside
the last merged one extends it when it ends later, and an interval that starts
after it begins a new one.
"""

from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda pair: pair[0])
        merged = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                if end > merged[-1][1]:
                    merged[-1][1] = end
            else:
                merged.append([start, end])
        return merged
