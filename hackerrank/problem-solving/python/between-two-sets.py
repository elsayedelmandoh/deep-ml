"""HackerRank (Algorithms): Between Two Sets.

Count the integers x such that every element of a divides x and x
divides every element of b.
"""

import sys


def getTotalX(a, b):
    return sum(
        1
        for x in range(1, max(b) + 1)
        if all(x % ai == 0 for ai in a) and all(bj % x == 0 for bj in b)
    )


def main():
    numbers = [int(x) for x in sys.stdin.read().split()]
    if len(numbers) < 2:
        return
    n, m = numbers[0], numbers[1]
    a = numbers[2:2 + n]
    b = numbers[2 + n:2 + n + m]
    print(getTotalX(a, b))


if __name__ == "__main__":
    main()
