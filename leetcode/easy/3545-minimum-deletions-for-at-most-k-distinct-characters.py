"""3545. Minimum Deletions for At Most K Distinct Characters (Easy).

Given a lowercase string s and an integer k, delete characters so the
remaining string has at most k distinct characters, minimising deletions.

Approach: count character frequencies. If there are more than k distinct
characters, whole characters must be removed; removing the least frequent
ones first costs the fewest deletions, so sort the frequencies and sum the
smallest (distinct - k) of them.
"""

from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        frequencies = sorted(Counter(s).values())
        excess = len(frequencies) - k
        if excess <= 0:
            return 0
        return sum(frequencies[:excess])
