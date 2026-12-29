import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    residuals = y_true - X @ w
    return float(np.mean(residuals ** 2) + alpha * np.sum(w ** 2))
