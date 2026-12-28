import numpy as np
def log_softmax(scores):
        return np.round((scores - np.max(scores)) - np.log(np.sum(np.exp(scores - np.max(scores)))), 4)
        