"""1844. Replace All Digits with Characters
LeetCode - Easy

The string s has lowercase English letters at even indexes and digits at odd
ones. Every digit is replaced by the letter that sits that many places after the
letter in front of it, so "a1c1e1" becomes "abcdef".

Approach: copy the string to a list and walk the odd positions, shifting the
letter before each digit with ord and chr, then join the list back into a string.
"""

class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(s), 2):
            res[i] = chr(ord(res[i - 1]) + int(s[i]))
        return "".join(res)
