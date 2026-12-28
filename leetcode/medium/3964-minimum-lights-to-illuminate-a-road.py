class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        lit = [False] * n
        for i, v in enumerate(lights):
            if v:
                for j in (i - 1, i, i + 1):
                    if 0 <= j < n:
                        lit[j] = True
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
