"""1202. Smallest String With Swaps
LeetCode - Medium

Given a string s and pairs of indexes that may be swapped any number of times,
return the lexicographically smallest string reachable. Solved as the daily challenge on 2026-12-02.

Approach: union-find joins every index that can be swapped with another into a
group, since any arrangement inside a group is reachable. Each group's characters
are sorted and written back into that group's indexes in order.
"""

from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for a, b in pairs:
            union(a, b)

        groups = {}
        for i in range(n):
            groups.setdefault(find(i), []).append(i)

        res = list(s)
        for idxs in groups.values():
            chars = sorted(res[i] for i in idxs)
            for i, c in zip(idxs, chars):
                res[i] = c
        return "".join(res)
