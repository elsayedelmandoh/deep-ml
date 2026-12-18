"""Tuples
HackerRank - Basic Data Types

Given n integers, put them in a tuple and print the hash of that tuple.

Approach: build the tuple from the input line and print hash() of it.
"""

if __name__ == '__main__':
    n = int(input())
    integer_list = map(int, input().split())
    t = tuple(integer_list)
    print(hash(t))
