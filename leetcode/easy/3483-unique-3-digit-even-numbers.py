from collections import Counter
from itertools import permutations


class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        available = Counter(digits)
        count = 0
        for hundreds, tens, ones in set(permutations(digits, 3)):
            if hundreds == 0 or ones % 2:
                continue
            used = Counter((hundreds, tens, ones))
            if all(used[d] <= available[d] for d in used):
                count += 1
        return count
