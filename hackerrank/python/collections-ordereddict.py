from collections import OrderedDict

n = int(input())
od = OrderedDict()
for _ in range(n):
    parts = input().rsplit(" ", 1)
    name, price = parts[0], int(parts[1])
    od[name] = od.get(name, 0) + price

for k, v in od.items():
    print(k, v)
