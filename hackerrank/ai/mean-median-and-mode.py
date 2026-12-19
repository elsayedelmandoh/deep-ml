from collections import Counter

n = int(input().strip())
arr = list(map(int, input().split()))

mean = sum(arr) / n
s = sorted(arr)
if n % 2 == 0:
    median = (s[n // 2 - 1] + s[n // 2]) / 2
else:
    median = float(s[n // 2])

counts = Counter(arr)
top = max(counts.values())
mode = min(k for k, v in counts.items() if v == top)

print(f"{mean:.1f}")
print(f"{median:.1f}")
print(mode)
