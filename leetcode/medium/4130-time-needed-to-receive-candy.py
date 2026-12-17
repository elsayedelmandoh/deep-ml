"""4130. Time Needed to Receive Candy
LeetCode - Medium

The adults' queue holds numAdults people and the children's queue holds
numChildren children followed by Bob. Every five minutes, starting at time 0, a
bag of 12 candies is handed out: 8 to the children's queue and 4 to the adults',
with any share a queue cannot use going to the other one. Return the time Bob
gets his candy.

Approach: simulate the bags. Take up to 8 children and up to 4 adults, pass any
candies left over to whichever queue still has people, and stop as soon as the
children's queue, Bob included, is empty.
"""

class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        a = numAdults
        c = numChildren + 1
        t = 0
        while True:
            cTake = min(c, 8)
            aTake = min(a, 4)
            left = 12 - cTake - aTake
            if left > 0:
                add = min(c - cTake, left)
                cTake += add
                left -= add
            if left > 0:
                add = min(a - aTake, left)
                aTake += add
                left -= add
            c -= cTake
            a -= aTake
            if c == 0:
                return t
            t += 5
