def k_fold_cross_validation(n_samples: int, k: int = 5, shuffle: bool = False, random_state: int = None, n_splits: int = None):
    if n_splits is not None:
        k = n_splits
    indices = list(range(n_samples))
    if shuffle:
        seed = 42 if random_state is None else random_state
        try:
            import numpy as np
            indices = np.random.RandomState(seed).permutation(n_samples).tolist()
        except ImportError:
            import random
            random.Random(seed).shuffle(indices)
    base = n_samples // k
    remainder = n_samples % k
    sizes = [base + (1 if i < remainder else 0) for i in range(k)]
    folds = []
    start = 0
    for size in sizes:
        test = indices[start:start + size]
        train = indices[:start] + indices[start + size:]
        folds.append((train, test))
        start += size
    return folds