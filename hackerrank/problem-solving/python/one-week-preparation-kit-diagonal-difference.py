"""Diagonal Difference
HackerRank - 1 Week Preparation Kit

Given a square matrix, return the absolute difference between the sums of its
two diagonals.

Approach: one loop over the rows, adding the main diagonal element and the mirrored
element on the other diagonal, then returning the absolute difference of the two
sums.
"""

import math
import os
import random
import re
import sys

#
# Complete the 'diagonalDifference' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY arr as parameter.
#

def diagonalDifference(arr):
    n = len(arr)
    a = b = 0
    for i in range(n):
        a += arr[i][i]
        b += arr[i][n - 1 - i]
    return abs(a - b)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    result = diagonalDifference(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
