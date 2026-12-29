import numpy as np


def linear_beta_schedule(T: int, beta_start: float = 0.0001, beta_end: float = 0.02) -> dict:
    if T <= 0:
        raise ValueError("T must be positive")
    betas = np.linspace(beta_start, beta_end, T)
    alphas = 1.0 - betas
    alpha_bars = np.cumprod(alphas)
    return {"betas": betas, "alphas": alphas, "alpha_bars": alpha_bars}
