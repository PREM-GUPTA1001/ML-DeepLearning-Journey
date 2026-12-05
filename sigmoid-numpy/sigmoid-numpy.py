import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Convert input into a NumPy array
    x = np.array(x)

    # Apply the sigmoid formula: 1 / (1 + e^(-x))
    result = 1 / (1 + np.exp(-x))

    # Return a float for scalar input, otherwise return a NumPy array
    return result.item() if result.ndim == 0 else result