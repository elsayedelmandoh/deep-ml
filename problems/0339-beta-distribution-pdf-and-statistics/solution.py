import math


def beta_pdf(x: float, alpha: float, beta: float) -> float:
    if alpha <= 0 or beta <= 0:
        raise ValueError("alpha and beta must be positive")
    if x < 0.0 or x > 1.0:
        return 0.0
    log_norm = math.lgamma(alpha + beta) - math.lgamma(alpha) - math.lgamma(beta)
    if x == 0.0:
        return math.exp(log_norm) if alpha == 1.0 else (math.inf if alpha < 1.0 else 0.0)
    if x == 1.0:
        return math.exp(log_norm) if beta == 1.0 else (math.inf if beta < 1.0 else 0.0)
    return math.exp(log_norm + (alpha - 1.0) * math.log(x) + (beta - 1.0) * math.log(1.0 - x))


def beta_distribution(x: float, alpha: float, beta: float) -> dict:
    if alpha <= 0 or beta <= 0:
        raise ValueError("alpha and beta must be positive")
    total = alpha + beta
    mean = alpha / total
    variance = alpha * beta / (total ** 2 * (total + 1.0))
    mode = (alpha - 1.0) / (total - 2.0) if alpha > 1.0 and beta > 1.0 else None
    return {"pdf": beta_pdf(x, alpha, beta), "mean": mean, "variance": variance, "mode": mode}
