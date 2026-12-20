"""HackerRank (Python track): Set .union() Operation.

Two newspapers have sets of subscriber roll numbers; print how many
students are subscribed to at least one of them, the size of the union.
"""


def main():
    input()
    english = set(map(int, input().split()))
    input()
    french = set(map(int, input().split()))
    print(len(english.union(french)))


if __name__ == "__main__":
    main()
