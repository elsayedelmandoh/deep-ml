import sys


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    english = {int(next(it)) for _ in range(n)}
    b = int(next(it))
    french = {int(next(it)) for _ in range(b)}
    print(len(english ^ french))


if __name__ == "__main__":
    main()
