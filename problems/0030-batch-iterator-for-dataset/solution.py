from typing import Any, List, Optional

import numpy as np


def batch_iterator(
    X: np.ndarray,
    y: Optional[np.ndarray] = None,
    batch_size: int = 64,
    drop_last: bool = False,
) -> List[Any]:
    """Split X (and y, when given) into consecutive batches.

    Each batch is [X_batch, y_batch] when y is provided, otherwise X_batch
    alone. The last batch keeps its short length unless drop_last is set.
    An empty X gives an empty list.
    """
    batches: List[Any] = []
    if batch_size is None or batch_size <= 0:
        return batches
    n = len(X)
    for start in range(0, n, batch_size):
        end = min(start + batch_size, n)
        if drop_last and end - start < batch_size:
            break
        X_batch = X[start:end]
        if y is None:
            batches.append(X_batch)
        else:
            batches.append([X_batch, y[start:end]])
    return batches
