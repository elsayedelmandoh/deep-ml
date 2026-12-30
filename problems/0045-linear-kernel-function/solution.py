import numpy as np

def kernel_function(x1, x2):
    return round(float(np.dot(x1, x2)), 3)
