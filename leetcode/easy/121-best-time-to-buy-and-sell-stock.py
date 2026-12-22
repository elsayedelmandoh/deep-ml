"""121. Best Time to Buy and Sell Stock (Easy).

Given daily prices, buy on one day and sell on a later day to maximise
profit; return the maximum profit, or 0 if none is possible.

Approach: one pass keeping the lowest price seen so far; the best profit
for selling today is today's price minus that minimum.
"""

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = prices[0]
        best = 0
        for price in prices:
            lowest = min(lowest, price)
            best = max(best, price - lowest)
        return best
