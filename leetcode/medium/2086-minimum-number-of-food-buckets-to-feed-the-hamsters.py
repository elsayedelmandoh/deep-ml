"""2086. Minimum Number of Food Buckets to Feed the Hamsters
LeetCode - Medium

The string hamsters holds 'H' for a hamster and '.' for an empty spot. A bucket
in one spot feeds the hamsters next to it, and every hamster must be fed. Return
the minimum number of buckets, or -1 when some hamster cannot be fed.

Approach: one left-to-right greedy pass. A hamster that already has a bucket on
its left is fed; otherwise put a bucket on its right when that spot is free, else
on its left, and return -1 when neither is available.
"""

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        ans = 0
        for i in range(n):
            if s[i] != 'H':
                continue
            if i > 0 and s[i - 1] == 'B':
                continue
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
                ans += 1
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                ans += 1
            else:
                return -1
        return ans
