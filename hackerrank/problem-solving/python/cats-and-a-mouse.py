#!/bin/python3

import os
import sys


def catAndMouse(x, y, z):
    dist_a = abs(z - x)
    dist_b = abs(z - y)
    if dist_a < dist_b:
        return "Cat A"
    if dist_b < dist_a:
        return "Cat B"
    return "Mouse C"


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    q = int(input().strip())
    for _ in range(q):
        x, y, z = map(int, input().rstrip().split())
        fptr.write(catAndMouse(x, y, z) + "\n")
    fptr.close()
