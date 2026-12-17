"""Matrix Vector Dot Product
Practice problem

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

Solution

1.0 What Are We Solving?

We want to calculate the dot product between a matrix and a vector.

We multiply each row in the matrix by the whole vector, element by element, and
add up the results.

Step-by-Step Mind Map to Solve

1. Understand the Input

- matrix = [[1, 2], [2, 4]] is a 2x2 matrix (2 rows, 2 columns).
- vector = [1, 2] is a list of 2 numbers.

2. Check Dimensions

- You can only multiply if the number of columns in the matrix equals the length
  of the vector: len(matrix[0]) == len(vector).

3. Loop Through Rows of Matrix

For each row: multiply each element of the row by the corresponding element of
the vector, add the results to get one number, and store it in a result list.

- Row 1: [1, 2] and vector [1, 2] -> (1*1 + 2*2) = 5
- Row 2: [2, 4] and vector [1, 2] -> (2*1 + 4*2) = 10

4. Return Result

If the dimensions match, return the list of results; otherwise return -1.

Step 1: check the dimensions. The matrix has 2 columns, so a vector of 2
elements is fine.

Step 2: loop through the rows. Row 1 gives (1*1 + 2*2) = 5, row 2 gives
(2*1 + 4*2) = 10, so the result is [5, 10].
"""


Matrix_A = [
  [1, 2],
  [2, 4]
]

Vector_B = [1, 2]


a = [[1, 2], [2, 4]]
b = [1, 2]


def matrix_dot_vector(matrix, vector):
    # Return a list where each element is the dot product of a row of 'matrix'
    # with 'vector'. If the number of columns in 'matrix' does not match the
    # length of 'vector', return -1.

    # step 1: check if matrix is not empty and matrix and vector dimensions are compatible
    if matrix and len(matrix[0]) == len(vector):
        result = []
        # step 2: loop through each row in matrix
        for row in matrix:
            dot = 0  # to store the dot product for this row
            for i in range(len(vector)):
                dot += row[i] * vector[i]
            result.append(dot)
        return result
    else:
        # incompatible dimensions
        return -1


# Test It!
print(matrix_dot_vector([[1, 2], [2, 4]], [1, 2]))  # -> [5, 10]
print(matrix_dot_vector([[1, 2, 3]], [1, 2]))       # -> -1 (invalid)
