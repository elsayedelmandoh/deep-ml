"""1201. Ugly Number III
LeetCode - Medium

An ugly number is a positive integer divisible by a, b or c. Given n, a, b and c,
return the n-th ugly number. Solved as the daily challenge on 2026-12-01.

Approach: binary search on the answer. Count how many numbers up to x are
divisible by a, b or c with inclusion-exclusion over the pairwise and triple
lowest common multiples, and move the bounds until the count reaches n.
"""

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        from math import gcd
        def lcm(x, y):
            return x * y // gcd(x, y)
        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)
        def count(x):
            return x // a + x // b + x // c - x // ab - x // bc - x // ac + x // abc
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
