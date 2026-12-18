"""Mini-Max Sum
HackerRank - 1 Week Preparation Kit

Given five positive integers, print the smallest and the largest sum that can be
made by adding exactly four of them.

Approach: sort the five values. The smallest sum of four leaves out the largest, and the
largest sum leaves out the smallest.
"""

import math
import os
import random
import re
import sys

#
# Complete the 'miniMaxSum' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def miniMaxSum(arr):
    a = sorted(arr)
    print(sum(a[:4]), sum(a[1:]))

if __name__ == '__main__':

    arr = list(map(int, input().rstrip().split()))

    miniMaxSum(arr)
