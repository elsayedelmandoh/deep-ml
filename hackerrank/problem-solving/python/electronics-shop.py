#!/bin/python3

import os
import sys


def getMoneySpent(keyboards, drives, b):
    best = -1
    drives_sorted = sorted(drives)
    for keyboard in keyboards:
        for drive in drives_sorted:
            total = keyboard + drive
            if total > b:
                break
            if total > best:
                best = total
    return best


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    bnm = input().split()
    b = int(bnm[0])
    n = int(bnm[1])
    m = int(bnm[2])
    keyboards = list(map(int, input().rstrip().split()))
    drives = list(map(int, input().rstrip().split()))
    money_spent = getMoneySpent(keyboards, drives, b)
    fptr.write(str(money_spent) + "\n")
    fptr.close()
