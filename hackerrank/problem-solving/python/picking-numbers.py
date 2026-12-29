#!/bin/python3

import os
from collections import Counter


def pickingNumbers(a):
    counts = Counter(a)
    return max(count + counts[x + 1] for x, count in counts.items())


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    n = int(input().strip())
    a = list(map(int, input().rstrip().split()))
    fptr.write(str(pickingNumbers(a)) + "\n")
    fptr.close()
