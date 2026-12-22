"""118. Pascal's Triangle (Easy).

Given numRows, return the first numRows rows of Pascal's triangle, where
each number is the sum of the two numbers directly above it and row edges
are 1.

Approach: build rows one at a time; each new row is 1, then pairwise sums
of the previous row, then 1.
"""

from typing import List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        triangle = []
        for _ in range(numRows):
            if not triangle:
                triangle.append([1])
            else:
                prev = triangle[-1]
                row = [1] + [prev[i] + prev[i + 1] for i in range(len(prev) - 1)] + [1]
                triangle.append(row)
        return triangle
