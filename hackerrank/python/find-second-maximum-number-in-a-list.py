if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))[:n]
    arr.sort()
    for i in arr[::-1]: 
        if i < max(arr):
            print(i)
            break
