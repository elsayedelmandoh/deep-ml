"""Symmetric Difference
HackerRank - Sets

Given two sets of integers, print the values that appear in exactly one of them,
in ascending order, one per line.

Approach: the symmetric difference of the two sets, sorted.
"""

n = int(input())
a = set(map(int, input().split()))
m = int(input())
b = set(map(int, input().split()))
for x in sorted(a.symmetric_difference(b)):
    print(x)
