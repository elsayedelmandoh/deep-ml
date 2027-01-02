n = int(input())
values = list(map(int, input().split()))
print(all(v > 0 for v in values) and any(str(v) == str(v)[::-1] for v in values))
