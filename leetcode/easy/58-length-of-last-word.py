"""LeetCode 58: Length of Last Word (Easy).

Given a string of words and spaces, return the length of the last word.

Approach: scan from the end, skip trailing spaces, then count the
non-space characters of the final word.
"""


class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        while i >= 0 and s[i] == " ":
            i -= 1
        length = 0
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1
        return length
