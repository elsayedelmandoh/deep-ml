import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    path = data[1] if len(data) > 1 else ''
    level = 0
    valleys = 0
    for ch in path[:n]:
        if ch == 'U':
            level += 1
            if level == 0:
                valleys += 1
        else:
            level -= 1
    print(valleys)

main()
