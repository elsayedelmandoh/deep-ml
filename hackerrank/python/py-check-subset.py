def main():
    for _ in range(int(input())):
        input()
        a = set(map(int, input().split()))
        input()
        b = set(map(int, input().split()))
        print(a.issubset(b))


if __name__ == "__main__":
    main()
