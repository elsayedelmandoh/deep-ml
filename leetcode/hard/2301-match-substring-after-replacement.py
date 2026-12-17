from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False
        pos = {}
        for i, ch in enumerate(s):
            pos[ch] = pos.get(ch, 0) | (1 << i)
        allow = {}
        for old, new in mappings:
            allow.setdefault(old, set()).add(new)
        for ch in sub:
            allow.setdefault(ch, set()).add(ch)
        mask = (1 << n) - 1
        for j, ch in enumerate(sub):
            reach = 0
            for c in allow[ch]:
                reach |= pos.get(c, 0)
            mask &= reach >> j
            if mask == 0:
                return False
        return True
