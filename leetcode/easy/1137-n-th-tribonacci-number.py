"""1137. N Th Tribonacci Number
LeetCode - Easy

create Tribonacci() function

Approach: T0 = 0, T1 = 1, T2 = 1, and every later term is the sum of the three
terms before it, so three rolling values carry the sequence in one pass.
"""


class Solution():
    def tribonacci(self, n):
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        first, second, third = 0, 1, 1
        for _ in range(n - 2):
            first, second, third = second, third, first + second + third
        return third
obj1 = Solution()
print(obj1.tribonacci(25))
