import math
import statistics
from collections import Counter


def solve() -> None:
    n = int(input())
    values = list(map(int, input().split()))
    mean = sum(values) / n
    median = statistics.median(values)
    counts = Counter(values)
    highest = max(counts.values())
    mode = min(value for value, count in counts.items() if count == highest)
    variance = sum((value - mean) ** 2 for value in values) / n
    sd = math.sqrt(variance)
    margin = 1.96 * sd / math.sqrt(n)
    print(f"{mean:.1f}")
    print(f"{median:.1f}")
    print(mode)
    print(f"{sd:.1f}")
    print(f"{mean - margin:.1f} {mean + margin:.1f}")


if __name__ == "__main__":
    solve()
