"""2582. Pass the Pillow
LeetCode - Easy

There are n people standing in a line labeled from 1 to n. The first person in the line is holding a pillow initially. Every second, the person holding the pillow passes it to the next person standing in the line. Once the pillow reaches the end of the line, the direction changes, and people continue passing the pillow in the opposite direction.

For example, once the pillow reaches the nth person they pass it to the n - 1th person, then to the n - 2th person and so on.
Given the two positive integers n and time, return the index of the person holding the pillow after time seconds.

Example 1:

Input: n = 4, time = 5
Output: 2
Explanation: People pass the pillow in the following way: 1 -> 2 -> 3 -> 4 -> 3 -> 2.
After five seconds, the 2nd person is holding the pillow.
Example 2:

Input: n = 3, time = 2
Output: 3
Explanation: People pass the pillow in the following way: 1 -> 2 -> 3.
After two seconds, the 3rd person is holding the pillow.

Constraints:

2 <= n <= 1000
1 <= time <= 1000

1. **Understand the Passing Pattern**:
   - People pass the pillow in a sequence until it reaches the end and then reverses direction.
   - For example, if `n = 4`:
     - The passing sequence would be: `1 -> 2 -> 3 -> 4 -> 3 -> 2 -> 1 -> 2 -> 3 -> 4 -> ...` and so on.

2. **Calculate the Effective Position**:
   - We can determine the effective position of the pillow by understanding the repeating pattern.
   - If `n` people are standing in line, the sequence of passing the pillow completes a full cycle (forward and backward) in `2 * (n - 1)` seconds.

3. **Find the Position**:
   - Using modulo operation, we can find the position in the current cycle:
     - Calculate `time % (2 * (n - 1))` to get the position within the current cycle.
     - If this value is less than `n`, it represents the forward pass.
     - If it is greater than or equal to `n`, it represents the backward pass.

Explanation:

1. **Cycle Calculation**:
   - We first calculate the cycle length which is `2 * (n - 1)`. This is the total time it takes for the pillow to go from the first person to the last and back to the first person.

2. **Effective Time Calculation**:
   - Using modulo operation, `effective_time = time % cycle_length` gives us the position within the current cycle.

3. **Determine the Position**:
   - If `effective_time` is less than `n`, the pillow is still in the forward pass direction, so the position is `effective_time + 1`.
   - If `effective_time` is greater than or equal to `n`, the pillow is in the backward pass direction, so the position is calculated as `2 * n - effective_time - 1`.
"""

class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        cycle_length = 2 * (n - 1)
        effective_time = time % cycle_length
        
        if effective_time < n:
            return effective_time + 1
        else:
            return 2 * n - effective_time - 1        
