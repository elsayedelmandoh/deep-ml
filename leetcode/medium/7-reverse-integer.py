"""7. Reverse Integer
LeetCode - Medium

Given a signed 32-bit integer x, return x with its digits reversed. If reversing
x causes the value to go outside the signed 32-bit range [-2^31, 2^31 - 1],
return 0.

Example: 123 returns 321, -123 returns -321, 120 returns 21, and 1534236469
returns 0 because its reverse does not fit.

Approach: peel the digits off one at a time and build the reversed number,
checking before each step that the next digit still fits inside 32 bits, so the
overflow is caught before it happens rather than after. The judge rejects
converting the reversed digits to an int in one go, so the range check runs
digit by digit.

This stands in for the reversed-list exercise: that one turned a number into a
reversed list of its digits, while the judge asks for the reversed number with
the overflow rule the exercise did not have.
"""


class Solution:
    def reverse(self, x: int) -> int:
        limit = 2 ** 31
        value = abs(x)
        reversed_value = 0
        while value:
            digit = value % 10
            if reversed_value > (limit - 1 - digit) // 10:
                return 0
            reversed_value = reversed_value * 10 + digit
            value //= 10
        return -reversed_value if x < 0 else reversed_value
