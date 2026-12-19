"""LeetCode 1961: Check If String Is a Prefix of Array (Easy).

Given a string s and an array of strings words, return True when s is
exactly the concatenation of the first k words for some positive k.

Approach: build the concatenation word by word and stop as soon as it
equals s; if it grows past s or runs out of words, it can never match.
"""

from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        built = ""
        for word in words:
            built += word
            if built == s:
                return True
            if len(built) >= len(s):
                return False
        return False
