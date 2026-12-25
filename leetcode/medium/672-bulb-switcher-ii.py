class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen = set()
        m = min(n, 6)
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    for d in (0, 1):
                        used = a + b + c + d
                        if used > presses or (presses - used) % 2:
                            continue
                        state = tuple(
                            1 ^ a ^ (b if i % 2 == 0 else c) ^ (d if i % 3 == 1 else 0)
                            for i in range(1, m + 1)
                        )
                        seen.add(state)
        return len(seen)
