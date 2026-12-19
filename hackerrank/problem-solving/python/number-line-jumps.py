"""HackerRank (Algorithms): Number Line Jumps.

Two kangaroos start at x1 and x2 and travel v1 and v2 units per jump.
Print YES if they ever land on the same point after the same number of
jumps, otherwise NO.
"""

import sys


def kangaroo(x1, v1, x2, v2):
    if v1 <= v2:
        return "NO"
    diff = x2 - x1
    step = v1 - v2
    if diff % step == 0 and diff // step >= 0:
        return "YES"
    return "NO"


def main():
    numbers = [int(x) for x in sys.stdin.read().split()]
    if len(numbers) < 4:
        return
    print(kangaroo(*numbers[:4]))


if __name__ == "__main__":
    main()
