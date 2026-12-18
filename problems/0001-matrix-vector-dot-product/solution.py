"""Matrix-Vector Dot Product
Deep-ML - problem 1 (Easy, Linear Algebra)

Write a Python function that computes the dot product of a matrix and a vector.
The function should return a list representing the resulting vector if the
operation is valid, or -1 if the matrix and vector dimensions are incompatible.
A matrix (a list of lists) can be dotted with a vector (a list) only if the
number of columns in the matrix equals the length of the vector. For example, an
n x m matrix requires a vector of length m.

Example:

    Input:
    a = [[1, 2], [2, 4]], b = [1, 2]

    Output:
    [5, 10]

Reasoning:

    Row 1: (1 * 1) + (2 * 2) = 1 + 4 = 5
    Row 2: (1 * 2) + (2 * 4) = 2 + 8 = 10

How to solve it:

We multiply each row in the matrix by the whole vector, element by element, and
add up the results.

1. Understand the input. a = [[1, 2], [2, 4]] is a 2x2 matrix, two rows and two
   columns. b = [1, 2] is a list of two numbers.

2. Check the dimensions. The multiplication is only valid when the number of
   columns in the matrix equals the length of the vector, which here is
   len(a[0]) == len(b). If it does not hold, return -1.

3. Walk the rows. For each row, multiply every element by the matching element
   of the vector, add those products to get one number, and keep it.

   Row 1: [1, 2] with [1, 2] gives (1*1 + 2*2) = 5
   Row 2: [2, 4] with [1, 2] gives (2*1 + 4*2) = 10

4. Return the list of results, or -1 when the dimensions do not match.

The NumPy version below is the same four steps with the loop left to NumPy:
turn the matrix and the vector into arrays, check the shapes the same way,
take the dot product and hand the result back as a plain list.
"""

from typing import List

import numpy


def matrix_dot_vector(a: List[List[int | float]], b: List[int | float]) -> List[int | float]:
    matrix = numpy.array(a)
    vector = numpy.array(b)

    if matrix.ndim != 2 or vector.ndim != 1 or matrix.shape[1] != vector.shape[0]:
        return -1

    return numpy.dot(matrix, vector).tolist()
