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
