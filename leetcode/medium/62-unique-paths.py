"""62. Unique Paths
LeetCode - Medium

A robot starts at the top-left corner of an m x n grid and may only move right or
down. Return how many distinct paths take it to the bottom-right corner.

Approach: top-down recursion over (row, column) with a memo table. Reaching the
last row or the last column leaves exactly one path, and every other cell adds the
paths from the cell below to the paths from the cell to its right.
"""

class Solution:
    def uniquePaths(self, m, n):
        
        def solve(i,j):
            if i==m-1 or j==n-1:
                return 1
            if dp[i][j]!=0:
                return dp[i][j]
            
            dp[i][j] = solve(i+1,j) + solve(i,j+1)
            return dp[i][j]
        
        dp = [[0 for i in range(n)] for j in range(m)]
        return solve(0,0)