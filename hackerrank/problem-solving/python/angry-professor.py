def angryProfessor(k, a):
    on_time = sum(1 for t in a if t <= 0)
    return "YES" if on_time < k else "NO"


if __name__ == "__main__":
    import os

    fptr = open(os.environ["OUTPUT_PATH"], "w")
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().split())
        a = list(map(int, input().split()))
        fptr.write(angryProfessor(k, a) + "\n")
    fptr.close()
