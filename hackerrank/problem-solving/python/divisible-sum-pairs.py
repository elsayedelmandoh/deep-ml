"""Divisible Sum Pairs (HackerRank Algorithms, Implementation).

Count pairs (i, j) with i < j such that ar[i] + ar[j] is divisible by k.

Approach: n <= 100, so a direct double loop over pairs is plenty.
"""

import os


def divisibleSumPairs(n, k, ar):
    return sum(
        1
        for i in range(n)
        for j in range(i + 1, n)
        if (ar[i] + ar[j]) % k == 0
    )


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    n, k = map(int, input().rstrip().split())
    ar = list(map(int, input().rstrip().split()))
    fptr.write(str(divisibleSumPairs(n, k, ar)) + "\n")
    fptr.close()
