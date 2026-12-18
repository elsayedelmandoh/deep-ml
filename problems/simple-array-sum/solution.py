"""Simple Array Sum
HackerRank - Warmup

Given an array of integers, find the sum of its elements.

Input format: the first line holds n, the size of the array; the second line
holds n space-separated integers.

Constraints: 0 < n and ar[i] <= 1000.

Approach: walk the array once, adding each element to a running total, and
return it.

This stands in for the summation exercise: that one summed the numbers typed on
a single line, while HackerRank hands the array in as a function argument after
reading n on its own line.
"""

import math
import os
import random
import re
import sys


#
# Complete the 'simpleArraySum' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY ar as parameter.
#

def simpleArraySum(ar):
    total = 0
    for value in ar:
        total += value
    return total


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    ar_count = int(input().strip())

    ar = list(map(int, input().rstrip().split()))

    result = simpleArraySum(ar)

    fptr.write(str(result) + '\n')

    fptr.close()
