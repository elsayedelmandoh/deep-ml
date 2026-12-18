"""3. Longest Substring Without Repeating Characters
LeetCode - Medium

Given a string s, return the length of the longest substring that has no
duplicate characters.

Approach: a sliding window with a map from each character to the last index it
was seen at. When a repeat lands inside the window, the window start moves just
past the earlier copy, and the best window length is kept as it goes.
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        best = start = 0
        for i, ch in enumerate(s):
            if ch in last and last[ch] >= start:
                start = last[ch] + 1
            last[ch] = i
            if i - start + 1 > best:
                best = i - start + 1
        return best
