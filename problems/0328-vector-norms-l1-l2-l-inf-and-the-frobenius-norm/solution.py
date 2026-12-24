import numpy as np
import math

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """
    if norm_type == 'l1':
        arr = arr.flatten()
        return sum(abs(x) for x in arr)
    elif norm_type == 'l2':
        arr = arr.flatten()
        return math.sqrt(sum(x**2 for x in arr))
    elif norm_type == 'linf':
        arr = arr.flatten()
        return max(abs(x) for x in arr)
    elif norm_type == 'frobenius':
        if arr.size == len(arr):
            raise ValueError('')
        arr = arr.flatten()
        s = 0
        for i in range(len(arr)):
            s += arr[i]**2

        return math.sqrt(s)
    else:
        raise ValueError('')
