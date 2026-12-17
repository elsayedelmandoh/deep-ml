from typing import List


class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:
        n = len(positions)
        robots = sorted(zip(positions, healths, directions, range(n)))
        
        stack = []
        for pos, health, dir, index in robots:
            if dir == 'R':
                stack.append((pos, health, dir, index))
            else:
                while stack and stack[-1][2] == 'R' and health > 0:
                    rpos, rhealth, rdir, rindex = stack[-1]
                    if rhealth > health:
                        stack[-1] = (rpos, rhealth - 1, rdir, rindex)
                        health = 0
                    elif rhealth < health:
                        health -= 1
                        stack.pop()
                    else:
                        stack.pop()
                        health = 0
                if health > 0:
                    stack.append((pos, health, dir, index))
        
        result = [0] * n
        for pos, health, dir, index in stack:
            result[index] = health

        return [health for health in result if health > 0]
