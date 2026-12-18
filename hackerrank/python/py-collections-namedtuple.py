"""Collections.namedtuple()
HackerRank - Collections

Given the column names of a spreadsheet and n rows of data, print the average of
the MARKS column to two decimals.

Approach: find the index of MARKS in the header and read that column from every row, then
print the mean.
"""

n = int(input())
cols = input().split()
idx = cols.index("MARKS")
total = 0
for _ in range(n):
    total += int(input().split()[idx])
print(f"{total / n:.2f}")
