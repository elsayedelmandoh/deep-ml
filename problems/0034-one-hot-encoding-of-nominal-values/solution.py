import numpy as np


def to_categorical(x, n_col=None):
    x = np.array(x)
    cols = int(np.max(x)) + 1 if n_col is None else n_col
    result = np.zeros((len(x), cols), dtype=int)
    for row, value in enumerate(x):
        result[row, int(value)] = 1
    return result
