"""Integers Come In All Sizes
HackerRank - Math

Read four integers a, b, c and d and print a to the power b plus c to the power
d, however large the result is.

Approach: the ** operator on Python integers, which have no size limit, so the exact value
comes out without any special handling.
"""

a = int(input())
b = int(input())
c = int(input())
d = int(input())
print(a**b + c**d)
