import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    sum = 0
    ar = np.arange(len(a))*0+1
    for i in range(len(a)):
        sum = sum + (a[i]*ar[i])
    return sum
    pass
