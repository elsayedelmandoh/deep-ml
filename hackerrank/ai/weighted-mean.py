n = int(input().strip())
arr = list(map(int, input().split()))
weights = list(map(int, input().split()))

total = sum(a * w for a, w in zip(arr, weights))
print(f"{total / sum(weights):.1f}")
