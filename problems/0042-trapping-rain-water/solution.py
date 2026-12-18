"""42. Trapping Rain Water
LeetCode - Hard

Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.
Example 1:

Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.

Example 2:

Input: height = [4,2,0,3,2,5]
Output: 9

Constraints:

n == height.length
1 <= n <= 2 * 104
0 <= height[i] <= 105

To solve the Trapping Rain Water problem, we can use a two-pointer approach. Here's a step-by-step guide to solving the problem:

1. **Understand the problem:**
   - We're given an array representing an elevation map, where the width of each bar is 1.
   - We need to compute how much water can be trapped after raining.

2. **Approach:**
   - We can visualize this problem by observing that the amount of water trapped at any position depends on the heights of the bars to its left and right.
   - For each position, the amount of water it can trap is determined by the minimum of the maximum heights of bars to its left and right, minus its own height.

3. **Algorithm:**
   - Initialize two pointers, left and right, pointing to the beginning and end of the array, respectively.
   - Initialize two variables, maxLeft and maxRight, to keep track of the maximum heights encountered from the left and right sides, respectively.
   - Initialize a variable to store the total trapped water, initially set to 0.
   - Iterate through the array:
     - Update maxLeft and maxRight to the maximum of their current values and the height at the corresponding pointer.
     - Calculate the amount of water that can be trapped at the current position as the minimum of maxLeft and maxRight, minus the height at the current position.
     - Add this amount to the total trapped water.
   - Move the pointer with the smaller height towards the other pointer.
   - Continue until the pointers meet.
   - Return the total trapped water.

4. **Code Implementation in Python:**

5. **Complexity Analysis:**
   - Time complexity: O(n) - We only iterate through the array once.
   - Space complexity: O(1) - We use only a constant amount of space for variables.
"""
from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        maxLeft, maxRight = 0, 0
        water = 0

        while left < right:
            if height[left] < height[right]:
                if height[left] >= maxLeft:
                    maxLeft = height[left]
                else:
                    water += maxLeft - height[left]
                left += 1
            else:
                if height[right] >= maxRight:
                    maxRight = height[right]
                else:
                    water += maxRight - height[right]
                right -= 1
        
        return water
