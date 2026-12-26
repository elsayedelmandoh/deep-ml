import numpy as np

def solve_jacobi(A, b, n):
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    x = np.zeros_like(b)
    for _ in range(n):
        x_new = np.zeros_like(x)
        for i in range(len(b)):
            s = b[i] - sum(A[i][j] * x[j] for j in range(len(b)) if j != i)
            x_new[i] = s / A[i][i]
        x = x_new
    return [round(float(v), 4) for v in x]