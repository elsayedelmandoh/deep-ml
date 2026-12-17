"""995. Minimum Number of K Consecutive Bit Flips
LeetCode - Hard

You are given a binary array nums and an integer k.

A k-bit flip is choosing a subarray of length k from nums and simultaneously changing every 0 in the subarray to 1, and every 1 in the subarray to 0.

Return the minimum number of k-bit flips required so that there is no 0 in the array. If it is not possible, return -1.

A subarray is a contiguous part of an array.

Example 1:

Input: nums = [0,1,0], k = 1
Output: 2
Explanation: Flip nums[0], then flip nums[2].
Example 2:

Input: nums = [1,1,0], k = 2
Output: -1
Explanation: No matter how we flip subarrays of size 2, we cannot make the array become [1,1,1].
Example 3:

Input: nums = [0,0,0,1,0,1,1,0], k = 3
Output: 3
Explanation:
Flip nums[0],nums[1],nums[2]: nums becomes [1,1,1,1,0,1,1,0]
Flip nums[4],nums[5],nums[6]: nums becomes [1,1,1,1,1,0,0,0]
Flip nums[5],nums[6],nums[7]: nums becomes [1,1,1,1,1,1,1,1]

Constraints:

1 <= nums.length <= 105
1 <= k <= nums.length

Approach

1. **Initialization**:
   - Initialize a counter to keep track of the number of flips needed.
   - Use an array to keep track of whether a bit has been flipped or not.

2. **Traverse the Array**:
   - Iterate through the array, and for each bit, determine if it needs to be flipped based on the flip state and whether it's currently a 0.

3. **Performing Flips**:
   - If a bit needs to be flipped, check if there's enough room to perform a k-bit flip.
   - If yes, flip the bit and update the flip state for the next k bits.
   - If not, return -1 since it's not possible to make all bits 1.

4. **Final Check**:
   - After traversing the array, check if all bits are 1 and return the count of flips.

Explanation of the Code

1. **Initialization**:
   - `flip` is used to keep track of the current flip state (0 or 1).
   - `flipped` is an array to mark if a flip starts at a particular index.
   - `result` keeps track of the number of flips performed.

2. **Traverse the Array**:
   - For each index `i`, update the `flip` state by XORing with `flipped[i - k]` if `i >= k`.
   - If the current bit (`nums[i]`) is equal to `flip`, it means this bit is in its original state and needs to be flipped.

3. **Performing Flips**:
   - Check if there's enough room to perform a k-bit flip (`i + k <= n`).
   - If possible, perform the flip by updating `flip`, incrementing the `result`, and marking the start of the flip in `flipped`.

4. **Final Check**:
   - If the loop completes without returning -1, return the total number of flips (`result`).
"""
from typing import List

class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        n = len(nums)
        flip = 0
        flipped = [0] * n
        result = 0

        for i in range(n):
            if i >= k:
                flip ^= flipped[i - k]
            
            if nums[i] == flip:
                if i + k > n:
                    return -1
                
                flip ^= 1
                result += 1
                flipped[i] = 1
    
        return result
