import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    A = np.array(A, dtype=float)
    ATA = A.T @ A
    eigvals, V = np.linalg.eigh(ATA)
    order = np.argsort(eigvals)[::-1]
    eigvals = np.maximum(eigvals[order], 0.0)
    V = V[:, order]
    sigma = np.sqrt(eigvals)
    Vt = V.T
    U = np.zeros((2, 2))
    for i in range(2):
        if sigma[i] > 1e-12:
            U[:, i] = (A @ V[:, i]) / sigma[i]
    for i in range(2):
        if sigma[i] <= 1e-12:
            other = U[:, 1 - i]
            if np.linalg.norm(other) > 0:
                U[:, i] = np.array([-other[1], other[0]])
            else:
                U[:, i] = np.eye(2)[:, i]
    return U, sigma, Vt