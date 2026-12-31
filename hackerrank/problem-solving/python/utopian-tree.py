#!/bin/python3

import os


def utopianTree(n):
    height = 1
    for cycle in range(1, n + 1):
        height = height * 2 if cycle % 2 == 1 else height + 1
    return height


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        fptr.write(str(utopianTree(n)) + "\n")
    fptr.close()
