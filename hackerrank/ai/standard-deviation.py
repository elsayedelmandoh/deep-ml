n = int(input().strip())
arr = list(map(int, input().split()))

mean = sum(arr) / n
variance = sum((x - mean) ** 2 for x in arr) / n
print(f"{variance ** 0.5:.1f}")
