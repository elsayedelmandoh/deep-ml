"""Python If-Else
HackerRank - Introduction

Given an integer n, print Weird when n is odd, Not Weird when n is even and
between 2 and 5, Weird when n is even and between 6 and 20, and Not Weird when n
is even and greater than 20.

Approach: one if and elif chain over the parity and the ranges.
"""

n = int(input().strip())
if n >= 1 and n <= 100:
    if n % 2 != 0:
        print("Weird")
    elif n % 2 == 0 and n in range(2,6):
        print("Not Weird")
    elif n % 2 == 0 and n in range(6,21):
        print("Weird")
    elif n % 2 == 0 and n > 20:
        print("Not Weird")    
