import numpy as np

def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    """
    Fit a linear regression model with the normal equation:
    theta = (X^T X)^-1 X^T y
    """
    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)
    theta = np.linalg.pinv(X.T @ X) @ X.T @ y
    theta = np.round(theta, 4)
    return [float(v) for v in theta]

