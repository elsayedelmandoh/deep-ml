"""5. Longest Palindromic Substring
LeetCode - Medium

Given a string s, return the longest palindromic substring of s.

Approach: expand around every centre (single character for odd lengths,
gap between characters for even lengths) and keep the longest palindrome
found. O(n^2) time, O(1) extra space.
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = ""
        for centre in range(len(s)):
            for lo, hi in ((centre, centre), (centre, centre + 1)):
                while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                    lo -= 1
                    hi += 1
                candidate = s[lo + 1:hi]
                if len(candidate) > len(best):
                    best = candidate
        return best
