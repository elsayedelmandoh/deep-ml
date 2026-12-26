"""3842. Toggle Light Bulbs
LeetCode - Easy (Daily Question 2026-12-26)

All bulbs start off; each element toggles that bulb. Return the indices
left on, sorted ascending.

Approach: count toggles per bulb with a set - toggling a bulb already in
the set removes it, otherwise it is added. Sort what remains.
"""


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)
            else:
                on.add(b)
        return sorted(on)
