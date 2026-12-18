"""Plus Minus
HackerRank - 1 Week Preparation Kit

Given an array of integers, print the ratios of positive, negative and zero
values, one per line, to six decimal places.

Approach: count the positives and the negatives, take the zeroes as the rest, and print
each count divided by the length of the array.
"""

import math
import os
import random
import re
import sys

#
# Complete the 'plusMinus' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def plusMinus(arr):
    n = len(arr)
    p = sum(1 for x in arr if x > 0)
    ng = sum(1 for x in arr if x < 0)
    z = n - p - ng
    print(f"{p / n:.6f}")
    print(f"{ng / n:.6f}")
    print(f"{z / n:.6f}")

if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    plusMinus(arr)
