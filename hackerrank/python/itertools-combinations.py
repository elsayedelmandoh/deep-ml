from itertools import combinations


def solve() -> None:
    s, k = input().split()
    letters = sorted(s)
    for size in range(1, int(k) + 1):
        for combo in combinations(letters, size):
            print("".join(combo))


if __name__ == "__main__":
    solve()
