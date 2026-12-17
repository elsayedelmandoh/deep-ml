"""3884. First Matching Character From Both Ends
LeetCode - Easy

Given a string s of length n, return the smallest index i where s[i] equals
s[n - 1 - i], or -1 if no such index exists.

Approach: walk the indexes upward and compare each character with its mirror on
the other end. The first index that matches is the smallest one by construction.
"""

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
