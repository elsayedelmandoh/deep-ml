"""242. Valid Anagram
LeetCode - Easy

Given two strings s and t, return true if t is an anagram of s, meaning both use
exactly the same letters the same number of times.

Approach: sort both strings and compare them. Two strings that sort to the same
sequence hold the same letters in the same counts.
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
