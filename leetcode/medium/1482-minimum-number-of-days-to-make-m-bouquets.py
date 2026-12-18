"""1482. Minimum Number of Days to Make M Bouquets
LeetCode - Medium

Problem Explanation

You are given an integer array `bloomDay`, an integer `m`, and an integer `k`.

- `bloomDay[i]` represents the day on which the `i-th` flower will bloom.
- To create a bouquet, you need to use `k` adjacent flowers from the garden.
- You need to make `m` bouquets from the garden.

The goal is to find the minimum number of days required to be able to make `m` bouquets. If it's impossible to make `m` bouquets, return `-1`.

Solution Approach

To solve this problem, we can utilize the binary search technique to efficiently determine the minimum number of days needed. Here are the steps:

1. **Check the Basic Feasibility**:
   - First, check if the total number of flowers needed (`m * k`) is greater than the number of flowers available (`n`). If so, return `-1` immediately because it's impossible to satisfy the requirement.

2. **Binary Search Setup**:
   - Initialize two pointers: `left` starting at `1` (minimum possible day) and `right` starting at the maximum value in `bloomDay`.
   - Use a while loop to continue searching until `left` equals `right`.

3. **Binary Search Execution**:
   - Calculate the middle day (`mid`) as `(left + right) // 2`.
   - Implement a helper function `canMakeBouquets(mid)` to check if it's possible to make `m` bouquets using `k` adjacent flowers on day `mid`.
   - If `canMakeBouquets(mid)` returns `True`, adjust `right` to `mid` to potentially find a smaller valid day.
   - If `canMakeBouquets(mid)` returns `False`, adjust `left` to `mid + 1` to search in the higher days.

4. **Helper Function `canMakeBouquets(mid)`**:
   - Iterate through the `bloomDay` array and count consecutive flowers that bloom on or before `mid`.
   - Whenever you find `k` consecutive flowers that can be used to form a bouquet, increment a counter.
   - If the counter reaches `m` during the iteration, return `True`.
   - If you finish iterating and haven't formed `m` bouquets, return `False`.

5. **Return the Result**:
   - After exiting the binary search loop, return `left`, which represents the minimum number of days required to make `m` bouquets.

Explanation of the Code:

- **Basic Check**: First, we check if it's feasible to create `m` bouquets with `k` flowers each.
- **Binary Search**: We use binary search to find the minimum number of days required.
- **Helper Function**: `canMakeBouquets(mid)` checks if it's possible to make `m` bouquets on day `mid`.
- **Result**: The function returns the minimum day found using binary search.

This approach ensures efficient solution to the problem by minimizing the number of days required to meet the bouquet creation criteria.
"""
from typing import List

class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1
        
        def canMakeBouquets(d):
            bouquets = 0
            flowers = 0
            for bloom in bloomDay:
                if bloom <= d:
                    flowers += 1
                    if flowers == k:
                        bouquets += 1
                        flowers = 0
                else:
                    flowers = 0
                if bouquets >= m:
                    return True
            return False

        left, right = 1, max(bloomDay)
        while left < right:
            mid = (left + right) // 2
            if canMakeBouquets(mid):
                right = mid
            else:
                left = mid + 1
        
        return left
