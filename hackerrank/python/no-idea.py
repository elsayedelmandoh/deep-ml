import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return
    n, m = data[0], data[1]
    arr = data[2:2 + n]
    a = set(data[2 + n:2 + n + m])
    b = set(data[2 + n + m:2 + n + 2 * m])
    happiness = sum(1 if x in a else -1 if x in b else 0 for x in arr)
    print(happiness)


if __name__ == "__main__":
    main()
