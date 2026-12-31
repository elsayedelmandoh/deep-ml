def orthogonal_projection(v: list[float], u: list[float]) -> list[float]:
    uu = sum(x * x for x in u)
    if uu == 0:
        return [0.0] * len(v)
    coeff = sum(a * b for a, b in zip(v, u)) / uu
    return [round(coeff * x, 4) for x in u]