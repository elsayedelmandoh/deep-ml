import math


def sigmoid(z: float) -> float:
    return round(1.0 / (1.0 + math.exp(-z)), 4)
