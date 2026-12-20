import numpy as np


def transform_matrix(A: list[list[int | float]], T: list[list[int | float]], S: list[list[int | float]]) -> list[list[int | float]]:
    try:
        a = np.array(A, dtype=float)
        t = np.array(T, dtype=float)
        s = np.array(S, dtype=float)
        if a.ndim != 2 or t.ndim != 2 or s.ndim != 2:
            return -1
        if t.shape[0] != t.shape[1] or s.shape[0] != s.shape[1]:
            return -1
        if t.shape[1] != a.shape[0] or a.shape[1] != s.shape[0]:
            return -1
        if abs(np.linalg.det(t)) < 1e-12 or abs(np.linalg.det(s)) < 1e-12:
            return -1
        return (np.linalg.inv(t) @ a @ s).tolist()
    except Exception:
        return -1
