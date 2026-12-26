"""Drawing Book
HackerRank - Algorithms (Implementation), Easy

A book of n pages has page 1 on the right; spreads are (2, 3), (4, 5),
and so on. Find the minimum page turns to reach page p from the front
or the back.

Approach: from the front it takes p // 2 turns; from the back it takes
n // 2 - p // 2 turns. The answer is the smaller of the two.
"""


def pageCount(n, p):
    return min(p // 2, n // 2 - p // 2)


if __name__ == "__main__":
    n = int(input().strip())
    p = int(input().strip())
    print(pageCount(n, p))
