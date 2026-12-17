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
