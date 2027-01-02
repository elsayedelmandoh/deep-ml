import numpy as np
from collections import Counter

def gini_impurity(y):
    if len(y) == 0:
        return 0.0
    counts = Counter(y)
    n = len(y)
    val = 1.0 - sum((c / n) ** 2 for c in counts.values())
    return round(val, 3)
