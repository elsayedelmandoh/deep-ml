"""Set .intersection() Operation
HackerRank - Sets

Given two sets of integers, print how many values they have in common.

Approach: read both sets and print the size of their intersection with the & operator.
"""

n = int(input())
a = set(map(int, input().split()))
m = int(input())
b = set(map(int, input().split()))
print(len(a & b))
