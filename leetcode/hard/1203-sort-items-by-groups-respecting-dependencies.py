# LeetCode 1203 - Sort Items by Groups Respecting Dependencies (Hard)
# Daily challenge 2026-12-03
# Two topological sorts: one over groups, one over items; then place items by group order.

from typing import List
from collections import deque, defaultdict


class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_g = defaultdict(list)
        group_g = defaultdict(list)
        item_in = [0] * n
        group_in = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_g[b].append(i)
                item_in[i] += 1
                if group[b] != group[i]:
                    group_g[group[b]].append(group[i])
                    group_in[group[i]] += 1

        def topo(count, g, indeg):
            q = deque(x for x in range(count) if indeg[x] == 0)
            res = []
            while q:
                x = q.popleft()
                res.append(x)
                for y in g[x]:
                    indeg[y] -= 1
                    if indeg[y] == 0:
                        q.append(y)
            return res if len(res) == count else []

        group_order = topo(m, group_g, group_in)
        if not group_order:
            return []
        item_order = topo(n, item_g, item_in)
        if not item_order:
            return []

        by_group = defaultdict(list)
        for i in item_order:
            by_group[group[i]].append(i)

        ans = []
        for g in group_order:
            ans.extend(by_group[g])
        return ans
