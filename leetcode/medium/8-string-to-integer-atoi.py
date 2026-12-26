"""8. String to Integer (atoi)
LeetCode - Medium

Implement myAtoi: skip leading whitespace, read an optional sign, then
consecutive digits; clamp the result to the signed 32-bit range.

Approach: walk the string once with an index, following the four steps
exactly, and clamp at the end.
"""


class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        while i < n and s[i] == " ":
            i += 1
        sign = 1
        if i < n and s[i] in "+-":
            sign = -1 if s[i] == "-" else 1
            i += 1
        value = 0
        while i < n and s[i].isdigit():
            value = value * 10 + int(s[i])
            i += 1
        value *= sign
        return max(-2**31, min(2**31 - 1, value))
