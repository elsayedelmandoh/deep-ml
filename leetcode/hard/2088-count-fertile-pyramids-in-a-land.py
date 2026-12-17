"""2088. Count Fertile Pyramids in a Land
LeetCode - Hard

A rectangular grid of 1 (fertile) and 0 (barren) cells. A pyramidal plot is a set
of fertile cells in a pyramid shape of height greater than one, either upright
with an apex on top or inverted with its apex at the bottom. Return how many
pyramids the grid holds.

Approach: dynamic programming on the height of the pyramid whose apex is at each
cell. An upright pyramid of height h at a cell needs the two pyramids of height
h - 1 under it, and the inverted pass does the same upwards, so one pass each way
counts every pyramid.
"""

from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_up(g):
            m, n = len(g), len(g[0])
            dp = [[0] * n for _ in range(m)]
            total = 0
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 1:
                        if i == m - 1:
                            dp[i][j] = 1
                        else:
                            left = dp[i + 1][j - 1] if j - 1 >= 0 else 0
                            mid = dp[i + 1][j]
                            right = dp[i + 1][j + 1] if j + 1 < n else 0
                            dp[i][j] = 1 + min(left, mid, right)
                        total += dp[i][j] - 1
            return total

        return count_up(grid) + count_up(grid[::-1])
