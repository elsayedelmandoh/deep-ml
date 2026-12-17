r"""633. Sum of Square Numbers
LeetCode - Medium

Given a non-negative integer c, decide whether there're two integers a and b such that a2 + b2 = c.

Example 1:

Input: c = 5
Output: true
Explanation: 1 * 1 + 2 * 2 = 5
Example 2:

Input: c = 3
Output: false

Constraints:

0 <= c <= 231 - 1

1. Brute Force Approach:

We could start by considering all possible pairs of integers (a, b) such that ( a^2 + b^2 = c ).

We iterate through all values of ‘a’ from 0 to (\sqrt{c}) and for each ‘a’, we calculate ‘b’ as (b = \sqrt{c - a^2} ).

If ‘b’ is an integer, we have found our pair, and we return true.

If we complete the loop without finding such a pair, we return false.

2. Using Mathematical Properties:

A number can be expressed as the sum of two squares if and only if its prime factorization has no prime congruent to 3 (mod 4) raised to an odd power.

This approach requires prime factorization of ‘c’ and checking the power of primes.

3. Two-pointer Approach:

Initialize two pointers: one at 0 (let’s call it ‘a’) and another at (\sqrt{c}) (let’s call it ‘b’).

While ‘a’ is less than or equal to ‘b’:

    Calculate ( currentSum = a^2 + b^2 ).

    If ( currentSum == c ), return true.

    If ( currentSum < c ), increment ‘a’.

    If ( currentSum > c ), decrement ‘b’.

    If no pair is found, return false.

4. Using Square Root:

Iterate through all values of ‘a’ from 0 to (\sqrt{c}).

For each ‘a’, calculate ( b^2 = c - a^2 ).

Check if ( b^2 ) is a perfect square (i.e., if ( b ) is an integer).

If it is, return true; otherwise, continue the loop.

5. Optimization with Square Root Check:

Similar to the previous approach but instead of calculating ( b ) directly, we use an efficient way to check if a number is a perfect square.

Explanation of the Two-pointer Approach

1. **Initialize Pointers**:

Start with `a` at 0 and `b` at the integer part of the square root of `c`.

2. **Iterate with Conditions**:

   - Calculate the sum of squares of `a` and `b`.

   - If the sum is equal to `c`, return `True` since we found a valid pair.

   - If the sum is less than `c`, increment `a` to increase the sum.

   - If the sum is greater than `c`, decrement `b` to decrease the sum.

3. **Terminate Loop**:

The loop continues until `a` surpasses `b`.

4. **Return Result**:

If no valid pair is found, return `False`.
"""

class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a = 0 
        b = int(math.sqrt(c))
        while a <= b:
            current_sum = a*a + b*b
            if current_sum == c:
                return True
            elif current_sum < c:
                a += 1
            else:
                b -= 1
        return False
