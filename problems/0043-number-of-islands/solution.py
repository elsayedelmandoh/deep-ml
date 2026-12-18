"""200. Number of Islands
LeetCode - Medium

Given a grid of '1' land and '0' water, return the number of islands, where an
island is land connected horizontally or vertically and surrounded by water.

Approach: scan every cell. A land cell that has not been visited starts a new
island, and an iterative depth-first flood fill marks all of its connected land
as water so it is never counted twice.
"""

from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue
                islands += 1
                stack = [(r, c)]
                grid[r][c] = "0"
                while stack:
                    i, j = stack.pop()
                    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ni, nj = i + di, j + dj
                        if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == "1":
                            grid[ni][nj] = "0"
                            stack.append((ni, nj))
        return islands
