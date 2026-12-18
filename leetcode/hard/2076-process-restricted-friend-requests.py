"""
LeetCode 2076. Process Restricted Friend Requests (Hard)
https://leetcode.com/problems/process-restricted-friend-requests/

Approach: union-find. A request (u, v) is accepted when merging u's and v's
components does not put any restricted pair into the same component.
Time: O(len(requests) * len(restrictions) * alpha(n)).
"""

from typing import List


class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        result: List[bool] = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                result.append(True)
                continue

            blocked = False
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    blocked = True
                    break

            if blocked:
                result.append(False)
                continue

            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            result.append(True)

        return result
