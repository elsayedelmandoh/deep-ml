"""Counting Sort 1
HackerRank - 1 Week Preparation Kit

Given an array of integers, return a frequency array of 100 counts, where the
value at each index is how many times that index appears in the input.

Approach: a list of 100 zeroes and one pass over the array, adding one at each value's
index.
"""

import math
import os
import random
import re
import sys

#
# Complete the 'countingSort' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def countingSort(arr):
    res = [0] * 100
    for x in arr:
        res[x] += 1
    return res

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = countingSort(arr)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
