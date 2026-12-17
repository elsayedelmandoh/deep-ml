"""Introduction to Sets
HackerRank - Sets

Given an array of heights, print the average of its distinct values.

Approach: average() turns the array into a set, which drops the duplicates, and divides the
sum by the number of distinct values.
"""

def average(array):
    s = set(array)
    return sum(s) / len(s)


if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)
