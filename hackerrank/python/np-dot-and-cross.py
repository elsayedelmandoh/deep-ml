"""Dot and Cross
HackerRank - Numpy

You are given two N x N arrays. Your task is to compute their matrix product.

Input format: the first line holds n; the next n lines hold the rows of the
first array; the following n lines hold the rows of the second array. Print the
matrix multiplication of the two.

Approach: read both matrices with numpy and let numpy.dot do the multiplication.

This stands in for the matrix-vector dot product exercise: that one multiplied a
matrix by a vector by hand and returned -1 when the dimensions did not fit,
while HackerRank multiplies two square matrices with numpy.
"""

import numpy

n = int(input())
first = numpy.array([input().split() for _ in range(n)], int)
second = numpy.array([input().split() for _ in range(n)], int)

print(numpy.dot(first, second))
