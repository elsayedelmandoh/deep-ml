"""HackerRank (Algorithms): Apple and Orange.

An apple tree stands at a and an orange tree at b; Sam's house spans
[s, t]. Each fruit lands its signed distance from its tree. Print how
many apples and then how many oranges land on the house, inclusive.
"""

import sys


def countApplesAndOranges(s, t, a, b, apples, oranges):
    apple_count = sum(1 for d in apples if s <= a + d <= t)
    orange_count = sum(1 for d in oranges if s <= b + d <= t)
    print(apple_count)
    print(orange_count)


def main():
    numbers = [int(x) for x in sys.stdin.read().split()]
    if not numbers:
        return
    s, t = numbers[0], numbers[1]
    a, b = numbers[2], numbers[3]
    m, n = numbers[4], numbers[5]
    apples = numbers[6:6 + m]
    oranges = numbers[6 + m:6 + m + n]
    countApplesAndOranges(s, t, a, b, apples, oranges)


if __name__ == "__main__":
    main()
