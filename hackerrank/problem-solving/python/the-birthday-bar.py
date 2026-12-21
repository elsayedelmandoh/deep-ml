import os


def birthday(s, d, m):
    return sum(1 for i in range(len(s) - m + 1) if sum(s[i:i + m]) == d)


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    n = int(input().strip())
    s = list(map(int, input().rstrip().split()))
    d, m = map(int, input().rstrip().split())
    fptr.write(str(birthday(s, d, m)) + "\n")
    fptr.close()
