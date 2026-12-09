import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:

    if arr.ndim not in (1, 2):
        raise ValueError("Input must be 1D or 2D array")

    if norm_type == "frobenius":
        if arr.ndim != 2:
            raise ValueError("Input must be 2D array")

        return float(np.linalg.norm(arr, ord='fro'))

    arr = arr.flatten()

    if norm_type == "l1":
        return float(np.linalg.norm(arr, ord=1))

    elif norm_type == "l2":
        return float(np.linalg.norm(arr, ord=2))

    elif norm_type == "linf":
        return float(np.linalg.norm(arr, ord=np.inf))

    else:
        raise ValueError("Invalid norm type")