"""1552. Magnetic Force between Two Balls
LeetCode - Medium

Image: Q44-1552-Magnetic-Force-Between-Two-Balls.jpg

Steps to Solve the Problem

1. **Understand the Problem Statement:**
   - We have `n` baskets, each at a distinct position.
   - We need to place `m` balls into these baskets.
   - The goal is to maximize the minimum magnetic force between any two balls.

2. **Constraints and Examples:**
   - `2 <= n <= 10^5`
   - `1 <= position[i] <= 10^9`
   - All positions are distinct.
   - `2 <= m <= position.length`

3. **Plan:**
   - **Sort the Positions:** The first step is to sort the array of basket positions.
   - **Binary Search for the Maximum Minimum Force:** Use binary search to determine the largest possible minimum force between any two balls.
   - **Check Feasibility:** For a given force, check if it's possible to place all `m` balls such that the minimum distance between any two balls is at least that force.

4. **Algorithm Details:**
   - **Sorting:** Sort the positions to facilitate easy checking of distances.
   - **Binary Search:**
     - The lower bound (`left`) is `1` (minimum possible force).
     - The upper bound (`right`) is `position[n-1] - position[0]` (maximum possible force).
     - For each mid-point in the binary search, check if we can place all `m` balls with at least `mid` distance apart.
   - **Feasibility Check:**
     - Start placing the first ball in the first position.
     - For each subsequent ball, place it in the next position that is at least `mid` distance away from the last placed ball.
     - If you can place all `m` balls this way, then `mid` is feasible.

Explanation of the Implementation:

1. **Sorting:** We sort the `position` array.
2. **Binary Search:** We perform a binary search on the possible values of the minimum distance.
3. **Feasibility Check (`canPlaceBalls` function):**
   - We attempt to place the balls such that each subsequent ball is placed at least `min_dist` away from the last placed ball.
   - If we can place all `m` balls this way, the current `mid` is feasible, and we try for a larger distance.
   - If we cannot place all `m` balls, we try a smaller distance.
"""
from typing import List

class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        def canPlaceBalls(min_dist):
            count, last_position = 1, position[0]
            for i in range(1, len(position)):
                if position[i] - last_position >= min_dist:
                    count += 1
                    last_position = position[i]
                    if count == m:
                        return True
            return False

        position.sort()
        left, right = 1, position[-1] - position[0]
        result = 0

        while left <= right:
            mid = (left + right) // 2
            if canPlaceBalls(mid):
                result = mid
                left = mid + 1
            else:
                right = mid - 1

        return result
