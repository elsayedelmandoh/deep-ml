from collections import deque

d = deque()
n = int(input())
for _ in range(n):
    cmd = input().split()
    getattr(d, cmd[0])(*map(int, cmd[1:]))

print(*d)
