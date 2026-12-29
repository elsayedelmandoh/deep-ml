import numpy as np

def cramers_rule(A, b):
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    det_a = np.linalg.det(A)
    if np.isclose(det_a, 0):
        return -1
    x = []
    for i in range(A.shape[1]):
        ai = A.copy()
        ai[:, i] = b
        x.append(np.linalg.det(ai) / det_a)
    return np.round(np.array(x), 4)
