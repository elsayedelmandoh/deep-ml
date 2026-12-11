import sys
from collections import Counter

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1 + n]))
    c = Counter(arr)
    best = max(c.values())
    print(min(k for k, v in c.items() if v == best))

main()
