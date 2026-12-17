"""1137. N Th Tribonacci Number
LeetCode - Easy

create Tribonacci() function
"""


class Solution():
    def Tribonacci(self,n):
        if n == 0:
            return 0
        if n == 1:
            return 1
        if n == 2:
            return 1
        return self.Tribonacci(n-1) + self.Tribonacci(n-2) + self.Tribonacci(n-3)
obj1 = Solution()
print(obj1.Tribonacci(25))
