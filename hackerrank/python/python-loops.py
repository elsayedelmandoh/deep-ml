"""Python Loops
HackerRank - python track
"""

if __name__ == '__main__':
    n = int(input())
    while n > 0:
        for i in range(n):
            print(i**2)
        break
