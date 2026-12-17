"""9. Palindrome Number
LeetCode - Easy

Given an integer x, return true if x reads the same from left to right as from
right to left.

Approach: a negative number is never a palindrome because of the minus sign. For
the rest, compare the number as a string with the same string reversed.
"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        s = str(x)
        return s == s[::-1]
