import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    Works with scalars, lists, and numpy arrays.
    """
    x = np.array(x)   # Convert list to NumPy array
    return 1 / (1 + np.exp(-x))