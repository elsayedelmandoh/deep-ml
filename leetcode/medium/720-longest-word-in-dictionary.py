"""720. Longest Word in Dictionary
LeetCode - Medium

Given an array of strings words representing an English dictionary, return the
longest word in words that can be built one character at a time by other words
in words. If there is more than one possible answer, return the longest word
with the smallest lexicographical order. If there is no answer, return the empty
string.

Example: ["w", "wo", "wor", "worl", "world"] returns "world", and
["a", "banana", "app", "appl", "ap", "apply", "apple"] returns "apple".

Approach: put the words in a set and walk them, keeping the best one so far. A
word counts only when every prefix of it is in the set, which is the "built one
character at a time" rule, and a tie goes to the smaller word.

This stands in for the longest-word exercise: that one returned the longest word
in a sentence, while the judge asks for the longest word in a dictionary that
can be built from the other entries.
"""


from typing import List


class Solution:
    def longestWord(self, words: List[str]) -> str:
        dictionary = set(words)
        best = ""
        for word in words:
            if len(word) < len(best):
                continue
            if len(word) == len(best) and word >= best:
                continue
            if all(word[:i] in dictionary for i in range(1, len(word) + 1)):
                best = word
        return best
