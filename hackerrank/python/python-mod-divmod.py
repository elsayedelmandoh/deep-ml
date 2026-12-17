"""Mod Divmod
HackerRank - Math

Given two integers a and b, print the integer division, the remainder and the
two of them as a tuple, one per line.

Approach: //, % and divmod, which returns the quotient and the remainder together.
"""

a = int(input())
b = int(input())
print(a // b)
print(a % b)
print(divmod(a, b))
