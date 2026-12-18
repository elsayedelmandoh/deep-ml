"""97. Interleaving String
LeetCode - Medium

Given strings s1, s2 and s3, decide whether s3 can be formed by interleaving s1
and s2, keeping the order of the characters inside each.

Approach: dynamic programming over how many characters of s1 and of s2 have been
used. dp[i][j] is true when the first i + j characters of s3 can be built from
s1[:i] and s2[:j], each cell taking the character from s1 or from s2.
"""

class Solution(object):
    def isInterleave(self, s1, s2, s3):
        m, n = len(s1), len(s2)
        
        if m + n != len(s3):
            return False
        
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True
        
        for i in range(1, m + 1):
            dp[i][0] = dp[i - 1][0] and s1[i - 1] == s3[i - 1]
            
        for j in range(1, n + 1):
            dp[0][j] = dp[0][j - 1] and s2[j - 1] == s3[j - 1]
            
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                choose_s1, choose_s2 = False, False
                
                if s1[i - 1] == s3[i + j - 1]:
                    choose_s1 = dp[i - 1][j]
                    
                if s2[j - 1] == s3[i + j - 1]:
                    choose_s2 = dp[i][j - 1]
                    
                dp[i][j] = choose_s1 or choose_s2

        return dp[m][n]
        