class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        level = x
        while level < 100:
            cost = fastRate if level < 70 else slowRate
            if t < cost:
                break
            t -= cost
            level += 1
        return level
