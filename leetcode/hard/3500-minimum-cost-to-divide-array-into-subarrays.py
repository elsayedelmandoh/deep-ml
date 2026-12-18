from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        # A segment that is the t-th segment contributes k * t * (its cost sum).
        # Summed over segments this equals k * pref_cost[n] plus, for every cut
        # after position j, k * (pref_cost[n] - pref_cost[j]).
        inf = float("inf")
        dp = [inf] * (n + 1)
        dp[0] = 0
        for i in range(1, n + 1):
            pi = pref_nums[i]
            ci = pref_cost[i]
            best = inf
            for j in range(i):
                value = dp[j] + pi * (ci - pref_cost[j])
                if j:
                    value += k * (pref_cost[n] - pref_cost[j])
                if value < best:
                    best = value
            dp[i] = best
        return dp[n] + k * pref_cost[n]
