import numpy as np


def shuffle_data(X, y, seed=None):
    X = np.array(X)
    y = np.array(y)
    if seed is not None:
        np.random.seed(seed)
    idx = np.random.permutation(len(X))
    return X[idx], y[idx]
