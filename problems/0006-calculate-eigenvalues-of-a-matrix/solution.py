import math

def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    """
    Calculate the eigenvalues of a 2x2 matrix, highest first.
    """
    a, b = matrix[0]
    c, d = matrix[1]
    trace = a + d
    det = a * d - b * c
    disc = trace * trace - 4.0 * det
    if disc < 0:
        disc = 0.0
    root = math.sqrt(disc)
    hi = (trace + root) / 2.0
    lo = (trace - root) / 2.0
    return [float(hi), float(lo)]

