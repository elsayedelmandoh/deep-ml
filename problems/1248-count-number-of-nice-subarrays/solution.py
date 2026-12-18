"""1248. Count Number of Nice Subarrays
LeetCode - Medium

Given an array of integers nums and an integer k. A continuous subarray is called nice if there are k odd numbers on it.

Return the number of nice sub-arrays.

Example 1:

Input: nums = [1,1,2,1,1], k = 3
Output: 2
Explanation: The only sub-arrays with 3 odd numbers are [1,1,2,1] and [1,2,1,1].
Example 2:

Input: nums = [2,4,6], k = 1
Output: 0
Explanation: There are no odd numbers in the array.
Example 3:

Input: nums = [2,2,2,1,2,2,1,2,2,2], k = 2
Output: 16

Constraints:

1 <= nums.length <= 50000
1 <= nums[i] <= 10^5
1 <= k <= nums.length

1. Understand the Problem
- We need to find all continuous subarrays with exactly `k` odd numbers.
- The array `nums` contains integers, and we need to count subarrays where the number of odd integers is exactly `k`.

2. Explore Examples
- Example 1:
  - Input: `nums = [1,1,2,1,1]`, `k = 3`
  - Output: `2`
  - Explanation: The subarrays with 3 odd numbers are `[1,1,2,1]` and `[1,2,1,1]`.
- Example 2:
  - Input: `nums = [2,4,6]`, `k = 1`
  - Output: `0`
  - Explanation: There are no odd numbers in the array.
- Example 3:
  - Input: `nums = [2,2,2,1,2,2,1,2,2,2]`, `k = 2`
  - Output: `16`
  - Explanation: There are multiple subarrays with exactly 2 odd numbers.

3. Plan a Solution
1. **Use a Hash Map (or Dictionary):**
   - We can use a hash map to keep track of the count of subarrays with a certain number of odd numbers.
   - The key idea is to use a prefix sum-like approach to count the number of subarrays ending at each position with exactly `k` odd numbers.

2. **Prefix Sum Technique:**
   - Keep a running count of the number of odd numbers encountered so far (`current_odd_count`).
   - Use a hash map to store the frequency of `current_odd_count`.
   - For each element in the array, check if there exists a subarray with exactly `k` odd numbers by checking the hash map for `current_odd_count - k`.

Explanation of the Code:

1. **HashMap Initialization:**
   - `prefix_counts` keeps track of the frequency of prefix sums.
   - Initialize it with `{0: 1}` because a prefix sum of `0` occurs once initially.

2. **Iterate through the Array:**
   - For each number in `nums`, check if it is odd.
   - Update the `current_odd_count` accordingly.

3. **Check for Nice Subarrays:**
   - For each element, check if `(current_odd_count - k)` exists in the hash map.
   - If it exists, it means there are subarrays ending at the current position with exactly `k` odd numbers.

4. **Update HashMap:**
   - Update the hash map with the current prefix sum (`current_odd_count`).
"""
from typing import List

class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        prefix_counts = {0: 1}
        current_odd_count = 0
        nice_subarray_count = 0

        for num in nums:
            if num % 2 == 1:
                current_odd_count += 1

            if current_odd_count - k in prefix_counts:
                nice_subarray_count += prefix_counts[current_odd_count - k]

            if current_odd_count in prefix_counts:
                prefix_counts[current_odd_count] += 1
            else:
                prefix_counts[current_odd_count] = 1

        return nice_subarray_count
