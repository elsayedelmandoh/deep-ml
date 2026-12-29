from math import comb
from typing import List

import numpy as np


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # DP over subsets: dp[mask] is the best profit for placing exactly the
        # nodes in mask first. Masks are processed layer by layer (by popcount)
        # and each layer is transitioned with numpy, since n can be 22.
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u
        need = [prereq[i] | (1 << i) for i in range(n)]

        size = 1 << n
        masks = np.arange(size, dtype=np.int32)
        table = np.array([bin(i).count("1") for i in range(256)], dtype=np.int32)
        pop = table[masks & 255] + table[(masks >> 8) & 255] + table[(masks >> 16) & 255]
        order = np.argsort(pop)

        dp = np.full(size, -1, dtype=np.int32)
        dp[0] = 0
        start = 0
        for k in range(n):
            layer = masks[order[start:start + comb(n, k)]]
            start += comb(n, k)
            layer = layer[dp[layer] >= 0]
            if layer.size == 0:
                continue
            for i in range(n):
                # Node i can go next when it is not placed yet and all its
                # prerequisites are: (mask & need[i]) == prereq[i].
                src = layer[(layer & need[i]) == prereq[i]]
                if src.size:
                    dest = src | (1 << i)
                    cand = dp[src] + score[i] * (k + 1)
                    dp[dest] = np.maximum(dp[dest], cand)
        return int(dp[size - 1])
