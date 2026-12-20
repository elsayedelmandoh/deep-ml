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
