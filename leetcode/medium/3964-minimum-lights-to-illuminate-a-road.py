class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                lo = max(0, i - v)
                hi = min(n - 1, i + v)
                diff[lo] += 1
                if hi + 1 < n:
                    diff[hi + 1] -= 1
        lit = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            lit[i] = cur > 0
        added = 0
        i = 0
        while i < n:
            if lit[i]:
                i += 1
                continue
            p = min(i + 1, n - 1)
            added += 1
            for j in (p - 1, p, p + 1):
                if 0 <= j < n:
                    lit[j] = True
            i = p + 2
        return added
