from typing import List


from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        indeg = defaultdict(int)
        outdeg = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            outdeg[u] += 1
            indeg[v] += 1

        start = pairs[0][0]
        for u in outdeg:
            if outdeg[u] - indeg[u] == 1:
                start = u
                break

        path = []
        stack = [start]
        while stack:
            u = stack[-1]
            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
