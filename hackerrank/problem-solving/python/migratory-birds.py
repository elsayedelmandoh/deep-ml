"""Migratory Birds
HackerRank - Implementation

Given an array of bird type ids, return the id of the type sighted most often,
and the smallest id when more than one type shares the maximum.

Approach: count the sightings of each type with Counter, take the highest count, and pick
the smallest id that reaches it.
"""

import sys
from collections import Counter

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1 + n]))
    c = Counter(arr)
    best = max(c.values())
    print(min(k for k, v in c.items() if v == best))

main()
