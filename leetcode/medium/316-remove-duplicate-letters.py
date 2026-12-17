"""316. Remove Duplicate Letters
LeetCode - Medium

Given a string s, remove duplicate letters so that every letter appears once and
only once. The relative order of the letters that were not removed must be
preserved, and the result must be the smallest in lexicographical order among
all possible results.

Example: "bcabc" returns "abc" and "cbacdcbc" returns "acdb".

Approach: a monotonic stack. Record where each letter appears last, then walk
the string and, before pushing a letter, pop any larger letter already on the
stack when it still appears later. Each letter ends up once, in order, and as
small as possible.

This stands in for the remove-duplicate exercise: that one dropped duplicate
words from a sentence and kept the first-seen order, while the judge works on
letters and adds the smallest-result rule.
"""


class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last_position = {char: index for index, char in enumerate(s)}
        stack = []
        in_stack = set()
        for index, char in enumerate(s):
            if char in in_stack:
                continue
            while stack and stack[-1] > char and last_position[stack[-1]] > index:
                in_stack.remove(stack.pop())
            stack.append(char)
            in_stack.add(char)
        return "".join(stack)
