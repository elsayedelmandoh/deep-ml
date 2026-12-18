"""Lonely Integer
HackerRank - 1 Week Preparation Kit

Given an array where every element occurs twice except one, return the element
that occurs once.

Approach: exclusive-or every value together. The pairs cancel out and what is left is the
value that appears once.
"""

import math
import os
import random
import re
import sys

#
# Complete the 'lonelyinteger' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY a as parameter.
#

def lonelyinteger(a):
    r = 0
    for x in a:
        r ^= x
    return r

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    result = lonelyinteger(a)

    fptr.write(str(result) + '\n')

    fptr.close()
