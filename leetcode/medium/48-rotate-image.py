"""48. Rotate Image
LeetCode - Medium

Given an n x n matrix representing an image, rotate it 90 degrees clockwise, in
place.

Approach: transpose the matrix across its main diagonal by swapping each pair
(i, j) with (j, i), then reverse every row. Transpose then reverse is the same as
a quarter turn clockwise.
"""

from typing import List


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
