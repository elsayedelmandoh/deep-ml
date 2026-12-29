from collections import Counter


def main():
    k = int(input())
    rooms = list(map(int, input().split()))
    counts = Counter(rooms)
    # Every family room appears k times; the captain's room appears once.
    print(next(room for room, count in counts.items() if count == 1))


if __name__ == "__main__":
    main()
