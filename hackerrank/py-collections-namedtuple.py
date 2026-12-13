n = int(input())
cols = input().split()
idx = cols.index("MARKS")
total = 0
for _ in range(n):
    total += int(input().split()[idx])
print(f"{total / n:.2f}")
