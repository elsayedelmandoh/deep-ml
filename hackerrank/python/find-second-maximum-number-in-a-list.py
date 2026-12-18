"""Find Second Maximum Number in a List
HackerRank - python track

how take five elements from user using map function
"""

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))[:n]
    arr.sort()
    for i in arr[::-1]: 
        if i < max(arr):
            print(i)
            break
