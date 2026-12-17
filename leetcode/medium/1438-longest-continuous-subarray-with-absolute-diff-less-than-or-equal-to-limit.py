"""1438. Longest Continuous Subarray with Absolute Diff Less than or Equal to Limit
LeetCode - Medium

1. Understanding the Problem
- We need to find a subarray with the maximum length such that the absolute difference between any two elements in the subarray is less than or equal to a given `limit`.
- We can use a sliding window technique to maintain a subarray that satisfies the condition.

2. Explore Examples
- Example 1:
  - Input: `nums = [8,2,4,7]`, `limit = 4`
  - Output: `2`
  - Explanation: The longest subarray is `[2,4]` or `[4,7]`, both have maximum length 2.
- Example 2:
  - Input: `nums = [10,1,2,4,7,2]`, `limit = 5`
  - Output: `4`
  - Explanation: The longest subarray is `[2,4,7,2]` with length 4.
- Example 3:
  - Input: `nums = [4,2,2,2,4,4,2,2]`, `limit = 0`
  - Output: `3`
  - Explanation: The longest subarray is `[2,2,2]` with length 3.

3. Plan a Solution
1. **Use Sliding Window Technique:**
   - Maintain a window `[left, right]` such that the subarray within this window has an absolute difference between the maximum and minimum elements less than or equal to the `limit`.
   - Use two deques to keep track of the minimum and maximum elements in the current window.
   - Adjust the window size by moving the left pointer when the condition is not satisfied.
2. **Update the Result:**
   - Keep track of the maximum length of such a subarray encountered during the iteration.

4. Implement the Solution

Explanation of the Code:
1. **Sliding Window:**
   - The window is defined by the indices `[left, right]`.
   - The `right` pointer expands the window by iterating through the array.
   - The `left` pointer contracts the window when the condition is violated.

2. **Deques for Min and Max:**
   - `max_deque` maintains indices of elements in decreasing order.
   - `min_deque` maintains indices of elements in increasing order.
   - Both deques help in efficiently finding the maximum and minimum elements in the current window.

3. **Adjusting the Window:**
   - When the absolute difference between the maximum and minimum elements in the window exceeds the limit, increment the `left` pointer to shrink the window until the condition is satisfied.

4. **Updating the Result:**
   - The length of the current valid window is `right - left + 1`, and the result is updated to keep track of the maximum length encountered.
"""
from typing import List

class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        max_deque = deque()
        min_deque = deque()
        left = 0
        result = 0
        
        for right in range(len(nums)):
            while max_deque and nums[max_deque[-1]] <= nums[right]:
                max_deque.pop()
            max_deque.append(right)
            
            while min_deque and nums[min_deque[-1]] >= nums[right]:
                min_deque.pop()
            min_deque.append(right)
            
            while nums[max_deque[0]] - nums[min_deque[0]] > limit:
                left += 1
                if max_deque[0] < left:
                    max_deque.popleft()
                if min_deque[0] < left:
                    min_deque.popleft()
            
            result = max(result, right - left + 1)
        
        return result
