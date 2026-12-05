import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    rows = len(A)
    cols = len(A[0])

    # Transpose matrix mein rows aur columns swap ho jaate hain
    result = np.zeros((cols, rows), dtype=int)

    # Original matrix ke har element ko traverse karo
    for i in range(rows):
        for j in range(cols):

            # A[i][j] ko result[j][i] mein copy karo
            result[j][i] = A[i][j]

    # Transposed matrix return karo
    return result