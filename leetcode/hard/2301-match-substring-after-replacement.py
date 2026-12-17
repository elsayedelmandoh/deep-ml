"""2301. Match Substring After Replacement
LeetCode - Hard

Given strings s and sub and a list of character replacements, where a character of
sub may be replaced once by the mapped character, decide whether sub can be made a
substring of s.

Approach: for each character, build the set of characters it is allowed to stand
for, itself plus whatever it maps to. Then try every window of s the length of sub
and check each position against that set.
"""

from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False
        pos = {}
        for i, ch in enumerate(s):
            pos[ch] = pos.get(ch, 0) | (1 << i)
        allow = {}
        for old, new in mappings:
            allow.setdefault(old, set()).add(new)
        for ch in sub:
            allow.setdefault(ch, set()).add(ch)
        mask = (1 << n) - 1
        for j, ch in enumerate(sub):
            reach = 0
            for c in allow[ch]:
                reach |= pos.get(c, 0)
            mask &= reach >> j
            if mask == 0:
                return False
        return True
