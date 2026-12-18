"""1910. Remove All Occurrences of a Substring
LeetCode - Medium

Given two strings s and part, perform the following operation on s until all
occurrences of the substring part are removed: find the leftmost occurrence of
part and remove it. Return s after removing all occurrences of part.

Example: s = "daabcbaabcbc" with part = "abc" returns "dab", and
s = "axxxxyyyyb" with part = "xy" returns "ab".

Approach: build the answer one character at a time and, after each character,
check whether the end of what you have built is part. If it is, drop it. That is
the repeated leftmost removal done in a single pass.

This stands in for the remove-a-character exercise: that one removed every
occurrence of one character and ignored case, while the judge removes a whole
substring and is case sensitive.
"""


class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        stack = []
        for char in s:
            stack.append(char)
            if len(stack) >= len(part) and "".join(stack[-len(part):]) == part:
                del stack[-len(part):]
        return "".join(stack)
