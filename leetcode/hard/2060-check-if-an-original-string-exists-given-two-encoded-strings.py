from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        def expansions(s, i):
            # yields (next_index, length) for a digit run starting at i,
            # splitting the run into 1..3 digit numbers (no leading zeros
            # possible since digits are 1-9)
            total = 0
            j = i
            while j < len(s) and s[j].isdigit() and j - i < 3:
                total = total * 10 + int(s[j])
                j += 1
                yield j, total

        @lru_cache(maxsize=None)
        def dp(i, j, diff):
            # diff > 0: s1 side has `diff` extra wildcard chars pending
            # diff < 0: s2 side has -diff extra wildcard chars pending
            if i == n and j == m:
                return diff == 0
            if diff == 0:
                if i < n and s1[i].isdigit():
                    return any(dp(ni, j, length) for ni, length in expansions(s1, i))
                if j < m and s2[j].isdigit():
                    return any(dp(i, nj, -length) for nj, length in expansions(s2, j))
                if i < n and j < m and s1[i] == s2[j]:
                    return dp(i + 1, j + 1, 0)
                return False
            if diff > 0:
                # consume from s2 against pending wildcards
                if j >= m:
                    return False
                if s2[j].isdigit():
                    return any(dp(i, nj, diff - length) for nj, length in expansions(s2, j))
                return dp(i, j + 1, diff - 1)
            # diff < 0: consume from s1
            if i >= n:
                return False
            if s1[i].isdigit():
                return any(dp(ni, j, diff + length) for ni, length in expansions(s1, i))
            return dp(i + 1, j, diff + 1)

        return dp(0, 0, 0)
