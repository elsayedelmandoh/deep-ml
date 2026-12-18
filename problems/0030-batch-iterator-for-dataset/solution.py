"""Batch Iterator for Dataset
Deep-ML - problem 30 (Easy, Machine Learning)

Implement a batch iterator that produces batches from a numpy array X and an
optional numpy array y. The function should produce batches of a specified
size. If y is provided, each batch is an (X_batch, y_batch) pair; otherwise
each batch is an X_batch only. Returning a list of batches or yielding them
from a generator are both acceptable, because the tests consume the result
with list().

Example:

    Input:
    X = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]])
    y = np.array([1, 2, 3, 4, 5])
    batch_size = 2

    Output:
    [[[[1, 2], [3, 4]], [1, 2]],
     [[[5, 6], [7, 8]], [3, 4]],
     [[[9, 10]], [5]]]

How to solve it:

X holds 5 samples and the batch size is 2, so the data splits into 3 batches:
two full ones of 2 samples and a last one with the single sample left over.
The labels in y are cut with the same slice as X, so batch number i always
pairs rows i*size to (i+1)*size with their own labels.

1. Walk the row indices in steps of batch_size, from 0 to len(X).
2. Slice X on that window. Slicing already stops at the end of the array, so
   the final short batch needs no special case.
3. Slice y on the same window when y is given, and hand back the pair; with no
   y, hand back the X slice alone.
4. Yield instead of building a list, so a large dataset is never copied whole.
"""

from typing import Any, Iterator, List, Optional

import numpy
import numpy as np


def batch_iterator(
    X: numpy.ndarray,
    y: Optional[numpy.ndarray] = None,
    batch_size: int = 64,
) -> Iterator[List[Any]]:
    for start in range(0, len(X), batch_size):
        X_batch = X[start:start + batch_size]
        if y is None:
            yield X_batch
        else:
            y_batch = y[start:start + batch_size]
            yield [X_batch, y_batch]
