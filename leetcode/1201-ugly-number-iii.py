# LeetCode 1201 - Ugly Number III (Medium)
# Daily challenge 2026-12-01 - Accepted
# Binary search on the answer + inclusion-exclusion with LCM.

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
