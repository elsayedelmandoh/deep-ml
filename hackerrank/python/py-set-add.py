"""Set .add()
HackerRank - Sets

Read n country stamps, one per line, and print how many distinct stamps there
are.

Approach: add every stamp to a set and print its size.
"""

n = int(input())
stamps = set()
for _ in range(n):
    stamps.add(input().strip())
print(len(stamps))
