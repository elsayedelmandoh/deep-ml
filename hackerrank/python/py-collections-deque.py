"""Collections.deque()
HackerRank - Collections

Read a number of commands such as append, appendleft, pop and popleft with their
arguments, apply them to a deque in order, and print what it holds at the end.

Approach: getattr on the deque calls each command by its name, so no chain of ifs is
needed, and the final contents are printed unpacked.
"""

from collections import deque

d = deque()
n = int(input())
for _ in range(n):
    cmd = input().split()
    getattr(d, cmd[0])(*map(int, cmd[1:]))

print(*d)
