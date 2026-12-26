import numpy as np

def make_diagonal(x):
    x = np.array(x, dtype=float)
    return np.diag(x)