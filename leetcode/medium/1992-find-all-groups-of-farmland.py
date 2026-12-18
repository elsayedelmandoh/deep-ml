"""1992. Find All Groups of Farmland
LeetCode - Medium

Given a binary matrix land where 1 is farmland and 0 is forest, where every
farmland group is a rectangle, return [top row, left column, bottom row, right
column] for each group.

Approach: scan for the top-left corner of a group, which is a 1 with no 1 above
it and no 1 to its left, then walk right and down from there to find the
bottom-right corner of that rectangle.
"""

from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows = len(land)
        cols = len(land[0])
        groups = []

        for i in range(rows):
            for j in range(cols):
                if land[i][j] != 1:
                    continue
                if i > 0 and land[i - 1][j] == 1:
                    continue
                if j > 0 and land[i][j - 1] == 1:
                    continue

                bottom = i
                while bottom + 1 < rows and land[bottom + 1][j] == 1:
                    bottom += 1

                right = j
                while right + 1 < cols and land[i][right + 1] == 1:
                    right += 1

                groups.append([i, j, bottom, right])

        return groups
