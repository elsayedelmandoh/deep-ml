"""1052. Grumpy Bookstore Owner
LeetCode - Medium

There is a bookstore owner that has a store open for n minutes. Every minute, some number of customers enter the store. You are given an integer array customers of length n where customers[i] is the number of the customer that enters the store at the start of the ith minute and all those customers leave after the end of that minute.

On some minutes, the bookstore owner is grumpy. You are given a binary array grumpy where grumpy[i] is 1 if the bookstore owner is grumpy during the ith minute, and is 0 otherwise.

When the bookstore owner is grumpy, the customers of that minute are not satisfied, otherwise, they are satisfied.

The bookstore owner knows a secret technique to keep themselves not grumpy for minutes consecutive minutes, but can only use it once.

Return the maximum number of customers that can be satisfied throughout the day.

Example 1:

Input: customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], minutes = 3
Output: 16
Explanation: The bookstore owner keeps themselves not grumpy for the last 3 minutes.
The maximum number of customers that can be satisfied = 1 + 1 + 1 + 1 + 7 + 5 = 16.
Example 2:

Input: customers = [1], grumpy = [0], minutes = 1
Output: 1

Constraints:

n == customers.length == grumpy.length
1 <= minutes <= n <= 2 * 104
0 <= customers[i] <= 1000
grumpy[i] is either 0 or 1.

Problem Statement

We need to maximize the number of satisfied customers in a bookstore given the customers, grumpy, and minutes arrays. The bookstore owner can use a secret technique to keep themselves not grumpy for `minutes` consecutive minutes, and this can only be used once.

Step 1: Understand the Problem

- We have two arrays: `customers` and `grumpy` of the same length `n`.

- The array `customers` indicates the number of customers entering the store each minute.

- The array `grumpy` indicates whether the owner is grumpy (1) or not (0) each minute.

- We have a fixed `minutes` during which the owner can avoid being grumpy.

Step 2: Explore Examples

- Example 1:
  - Input: `customers = [1, 0, 1, 2, 1, 1, 7, 5]`, `grumpy = [0, 1, 0, 1, 0, 1, 0, 1]`, `minutes = 3`
  - Output: `16`

- Example 2:
  - Input: `customers = [1]`, `grumpy = [0]`, `minutes = 1`
  - Output: `1`

Step 3: Plan a Solution

1. **Base Satisfied Customers Calculation:**

   - Calculate the number of satisfied customers when the owner is not grumpy.

2. **Sliding Window Technique:**

   - Use a sliding window of size `minutes` to find the maximum additional satisfied customers by applying the non-grumpy technique.

   - For each window, calculate the extra customers that would be satisfied if the technique is used during that window.

Step 4: Choose the Best Approach

- Use the sliding window technique to calculate the maximum additional satisfied customers.

- Combine the base satisfied customers with the additional customers from the best window to get the final result.

Step 6: Optimize and Reflect

- The sliding window technique ensures the solution is efficient with O(n) time complexity.

- Reflect on how the sliding window helped in optimizing the additional satisfied customers calculation.
"""
from typing import List

class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        base_satisfied = 0
        for i in range(len(customers)):
            if grumpy[i] == 0:
                base_satisfied += customers[i]
        
        max_additional_satisfied = 0
        current_additional_satisfied = 0
        
        for i in range(minutes):
            if grumpy[i] == 1:
                current_additional_satisfied += customers[i]
        
        max_additional_satisfied = current_additional_satisfied
        
        for i in range(minutes, len(customers)):
            if grumpy[i] == 1:
                current_additional_satisfied += customers[i]
            if grumpy[i - minutes] == 1:
                current_additional_satisfied -= customers[i - minutes]
            
            max_additional_satisfied = max(max_additional_satisfied, current_additional_satisfied)
        
        return base_satisfied + max_additional_satisfied
