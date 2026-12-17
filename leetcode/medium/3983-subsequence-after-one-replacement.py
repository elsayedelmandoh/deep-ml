"""3983. Subsequence After One Replacement
LeetCode - Medium

You may replace at most one character in s with any lowercase letter. Return true
if s can be made a subsequence of t.

Approach: match s against t from the left and record where each prefix of s lands
in t, then match from the right and record where each suffix lands. A split where
the two sides leave a gap of at least two characters in t is a split where the one
replacement can bridge them.
"""

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        INF = m + 1
        pre = [INF] * (n + 1)
        pre[0] = -1
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pre[i + 1] = j
            j += 1
        if pre[n] != INF:
            return True
        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1
        for i in range(n):
            if pre[i] != INF and suf[i + 1] != -1 and suf[i + 1] - pre[i] >= 2:
                return True
        return False
