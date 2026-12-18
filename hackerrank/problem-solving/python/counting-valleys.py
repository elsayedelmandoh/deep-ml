"""Counting Valleys
HackerRank - Implementation

A hike is recorded as a string of U and D steps that starts and ends at sea
level. Return how many valleys it walked through, where a valley is a run below
sea level that starts with a step down from sea level and ends with a step back
up to it.

Approach: one pass keeping the current altitude. Every U step that brings the altitude
back to zero closes a valley, so that is where the count goes up.
"""

import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    path = data[1] if len(data) > 1 else ''
    level = 0
    valleys = 0
    for ch in path[:n]:
        if ch == 'U':
            level += 1
            if level == 0:
                valleys += 1
        else:
            level -= 1
    print(valleys)

main()
