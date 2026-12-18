"""itertools.product()
HackerRank - Itertools

Given two lists of integers, print the cartesian product of the two as a list of
tuples in order.

Approach: itertools.product over the two lists, printed unpacked so the tuples come out on
one line.
"""

from itertools import product

a = list(map(int, input().split()))
b = list(map(int, input().split()))
print(*product(a, b))
