"""7. Reverse Integer
LeetCode - Medium

Given a signed 32-bit integer x, return x with its digits reversed. If reversing
x causes the value to go outside the signed 32-bit range [-2^31, 2^31 - 1],
return 0.

Example: 123 returns 321, -123 returns -321, 120 returns 21, and 1534236469
returns 0 because its reverse does not fit.

Approach: keep the sign aside, reverse the digits of the absolute value, put the
sign back, and return 0 when the result no longer fits in 32 bits.

This stands in for the reversed-list exercise: that one turned a number into a
reversed list of its digits, while the judge asks for the reversed number with
the overflow rule the exercise did not have.
"""


class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        reversed_value = int(str(abs(x))[::-1]) * sign
        if reversed_value < -2**31 or reversed_value > 2**31 - 1:
            return 0
        return reversed_value
