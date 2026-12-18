"""Print Function
HackerRank - Introduction

Given an integer n, print the numbers from 1 to n as one string with nothing
between them.

Approach: loop from 1 to n and print each number with end='' so no separator is added.
"""

n = int(input())
for i in range(n):
    print(i+1,end="")
