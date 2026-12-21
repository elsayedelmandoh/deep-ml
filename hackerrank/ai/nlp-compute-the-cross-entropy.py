import math

n = int(input())
total = 0.0
for _ in range(n):
    p_str, y_str = input().split()
    p, y = float(p_str), int(y_str)
    total += -(y * math.log(p) + (1 - y) * math.log(1 - p))
print(f"{total / n:.2f}")
