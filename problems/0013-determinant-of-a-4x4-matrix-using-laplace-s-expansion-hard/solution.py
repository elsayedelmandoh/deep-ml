import numpy as np

def determinant_4x4(matrix: list[list[float|int]]) -> float:
    def det(m):
        n = len(m)
        if n == 1:
            return float(m[0][0])
        if n == 2:
            return float(m[0][0] * m[1][1] - m[0][1] * m[1][0])
        total = 0.0
        for j in range(n):
            minor = [row[:j] + row[j+1:] for row in m[1:]]
            total += ((-1) ** j) * m[0][j] * det(minor)
        return float(total)
    return det([list(row) for row in matrix])