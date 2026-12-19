"""LeetCode 28: Find the Index of the First Occurrence in a String (Easy).

Return the index of the first occurrence of needle in haystack, or -1
when needle does not occur.

Approach: Knuth-Morris-Pratt. The prefix function lets the scan skip
ahead on a mismatch without backing up in haystack, giving linear time.
"""

from typing import List


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0
        # Prefix function: longest proper prefix of needle[:i+1] that is
        # also a suffix of it.
        pi: List[int] = [0] * len(needle)
        length = 0
        for i in range(1, len(needle)):
            while length and needle[i] != needle[length]:
                length = pi[length - 1]
            if needle[i] == needle[length]:
                length += 1
            pi[i] = length
        matched = 0
        for i, ch in enumerate(haystack):
            while matched and ch != needle[matched]:
                matched = pi[matched - 1]
            if ch == needle[matched]:
                matched += 1
            if matched == len(needle):
                return i - len(needle) + 1
        return -1
