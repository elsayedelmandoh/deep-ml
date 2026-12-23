import numpy as np
def feature_scaling(data: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    data = np.array(data, dtype=float)
    standardized = (data - data.mean(axis=0)) / data.std(axis=0)
    normalized = (data - data.min(axis=0)) / (data.max(axis=0) - data.min(axis=0))
    return np.round(standardized, 4), np.round(normalized, 4)
