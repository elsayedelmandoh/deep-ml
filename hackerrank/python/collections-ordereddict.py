"""Collections.OrderedDict()
HackerRank - Collections

Read n lines of an item name and its price, add up the prices of repeated items,
and print each item with its total in the order the items first appeared.

Approach: an OrderedDict keeps the first-seen order. Each line is split at its last space
so a multi-word item name stays whole, and the price is added to that item's
running total.
"""

from collections import OrderedDict

n = int(input())
od = OrderedDict()
for _ in range(n):
    parts = input().rsplit(" ", 1)
    name, price = parts[0], int(parts[1])
    od[name] = od.get(name, 0) + price

for k, v in od.items():
    print(k, v)
