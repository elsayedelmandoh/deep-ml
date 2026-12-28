import sys
from collections import Counter


def main():
    lines = sys.stdin.read().split()
    if not lines:
        return
    n = int(lines[0])
    words = lines[1:1 + n]
    counts = Counter(words)
    print(len(counts))
    print(" ".join(str(counts[w]) for w in counts))


if __name__ == "__main__":
    main()
