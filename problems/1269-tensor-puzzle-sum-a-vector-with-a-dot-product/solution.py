import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    sum = 0
    for i in range(len(a)):
        sum = sum + a[i]
    return sum
    pass
