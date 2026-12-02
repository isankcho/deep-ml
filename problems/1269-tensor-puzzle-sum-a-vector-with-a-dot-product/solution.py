import numpy as np

def vector_sum(a: np.ndarray):
    ar = np.arange(len(a)) * 0 + 1
    return np.dot(a, ar)
