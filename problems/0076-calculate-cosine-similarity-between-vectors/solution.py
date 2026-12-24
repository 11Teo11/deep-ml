import numpy as np
import math
def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    return sum(v1[i]*v2[i] for i in range(len(v1)))/(math.sqrt(sum(x**2 for x in v1)) * math.sqrt(sum(x**2 for x in v2)))
