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
