"""70. Climbing Stairs
LeetCode - Easy

Approach: the ways to reach step n are the ways to reach the two steps below it
added together, so two rolling values carry the whole sequence in one pass.
"""


class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        previous, current = 1, 1
        for _ in range(n - 1):
            previous, current = current, previous + current
        return current
obj1 = Solution()
print(obj1.climbStairs(4))
