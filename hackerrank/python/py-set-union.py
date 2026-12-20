def main():
    input()
    english = set(map(int, input().split()))
    input()
    french = set(map(int, input().split()))
    print(len(english.union(french)))

if __name__ == "__main__":
    main()
