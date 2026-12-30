from collections import Counter
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        counts = Counter(arr)
        distinct = [s for s in arr if counts[s] == 1]
        return distinct[k - 1] if k <= len(distinct) else ""
